"""Verifies the messages SNS delivers to HTTP(S) endpoints.

The endpoint is public, so anyone can send it a message. SNS signs its own, and each names the
certificate to check the signature with.

Reference:
    https://docs.aws.amazon.com/sns/latest/dg/sns-verify-signature-of-message.html
"""

from __future__ import annotations

import base64
import datetime
import json
import re
import threading
from dataclasses import dataclass
from typing import TYPE_CHECKING, Literal, NotRequired, TypedDict

from zapros import (
    AsyncBaseHandler,
    AsyncClient,
    BaseHandler,
    Client,
    Response,
    StatusCodeError,
)

from capo_sns._auth._providers import MissingDependencyError
from capo_sns._rule_engine._aws_partition import aws_partition
from capo_sns._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_sns.errors import InvalidMessageError

if TYPE_CHECKING:
    from cryptography import x509
    from cryptography.exceptions import InvalidSignature
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.asymmetric import padding, rsa
else:
    try:
        from cryptography import x509
        from cryptography.exceptions import InvalidSignature
        from cryptography.hazmat.primitives import hashes
        from cryptography.hazmat.primitives.asymmetric import padding, rsa
    except ImportError:
        x509 = None

# aws_partition has a default for unknown strings. Enforce the syntax before
# interpolating any region into a host, even with topic_arns=None.
_TOPIC_ARN = re.compile(r"arn:([a-z-]+):sns:([a-z]{2,4}(?:-[a-z]+)+-[0-9]+):[^:]+:.+")
_PEM_FILENAME = re.compile(r"[A-Za-z0-9-]+\.pem")
# Zapros applies the read timeout to each read while streaming the response.
_DOWNLOAD_TIMEOUT = 10.0
# A real one has 2 KB.
_MAX_CERTIFICATE_SIZE = 64 * 1024
# Far more than one app gets messages with.
_MAX_KEYS = 100


class Notification(TypedDict):
    """A message that was published to the topic."""

    type: Literal["Notification"]
    message_id: str
    """The same if SNS delivers the message again."""
    topic_arn: str
    subject: NotRequired[str]
    message: str
    timestamp: datetime.datetime
    """When the message was published."""


class SubscriptionConfirmation(TypedDict):
    """Asks whether the endpoint wants the messages of a topic. To say yes, pass ``topic_arn`` and
    ``token`` to ``confirm_subscription``."""

    type: Literal["SubscriptionConfirmation"]
    message_id: str
    topic_arn: str
    message: str
    timestamp: datetime.datetime
    token: str
    subscribe_url: str
    """Opening it confirms the subscription too."""


class UnsubscribeConfirmation(TypedDict):
    """Says that the endpoint was unsubscribed. To undo it, pass ``topic_arn`` and ``token`` to
    ``confirm_subscription``."""

    type: Literal["UnsubscribeConfirmation"]
    message_id: str
    topic_arn: str
    message: str
    timestamp: datetime.datetime
    token: str
    subscribe_url: str
    """Opening it subscribes the endpoint again."""


SNSMessage = Notification | SubscriptionConfirmation | UnsubscribeConfirmation


def _require_cryptography() -> None:
    if x509 is None:
        raise MissingDependencyError(
            "cryptography is required to verify messages but is not installed; "
            "reinstall with the message-verifier feature enabled: capo-sns[message-verifier]"
        )


@dataclass(frozen=True)
class _Unverified:
    """A message whose signature isn't checked yet."""

    message: SNSMessage
    signed_text: str
    signature: bytes
    algorithm: hashes.SHA1 | hashes.SHA256
    certificate_url: str


def _string(data: dict[str, object], name: str) -> str:
    value = data.get(name)
    if not isinstance(value, str):
        raise InvalidMessageError(f"{name} is missing or not a string")
    return value


def _line(data: dict[str, object], name: str) -> str:
    """The signed text has a field per line. With line breaks in them, the text of a real message
    could be split into other fields. Only ``Message`` can have them, because it comes first."""
    value = _string(data, name)
    if "\n" in value:
        raise InvalidMessageError(f"{name} has a line break")
    return value


def _message(data: dict[str, object]) -> tuple[SNSMessage, str]:
    """The message, with only what the signature covers, and the text that SNS signed for it."""
    kind = data.get("Type")
    if kind not in (
        "Notification",
        "SubscriptionConfirmation",
        "UnsubscribeConfirmation",
    ):
        raise InvalidMessageError("the body is not an SNS message")
    message = _string(data, "Message")
    message_id = _line(data, "MessageId")
    topic_arn = _line(data, "TopicArn")
    signed_time = _line(data, "Timestamp")
    try:
        timestamp = datetime.datetime.fromisoformat(signed_time)
    except ValueError as error:
        raise InvalidMessageError("Timestamp is not a time") from error

    if kind == "Notification":
        notification = Notification(
            type="Notification",
            message_id=message_id,
            topic_arn=topic_arn,
            message=message,
            timestamp=timestamp,
        )
        subject_text = ""
        if "Subject" in data:
            notification["subject"] = _line(data, "Subject")
            subject_text = f"Subject\n{notification['subject']}\n"
        return notification, (
            f"Message\n{message}\n"
            f"MessageId\n{message_id}\n"
            f"{subject_text}"
            f"Timestamp\n{signed_time}\n"
            f"TopicArn\n{topic_arn}\n"
            "Type\nNotification\n"
        )

    token = _line(data, "Token")
    subscribe_url = _line(data, "SubscribeURL")
    signed_text = (
        f"Message\n{message}\n"
        f"MessageId\n{message_id}\n"
        f"SubscribeURL\n{subscribe_url}\n"
        f"Timestamp\n{signed_time}\n"
        f"Token\n{token}\n"
        f"TopicArn\n{topic_arn}\n"
        f"Type\n{kind}\n"
    )
    if kind == "SubscriptionConfirmation":
        return SubscriptionConfirmation(
            type="SubscriptionConfirmation",
            message_id=message_id,
            topic_arn=topic_arn,
            message=message,
            timestamp=timestamp,
            token=token,
            subscribe_url=subscribe_url,
        ), signed_text
    return UnsubscribeConfirmation(
        type="UnsubscribeConfirmation",
        message_id=message_id,
        topic_arn=topic_arn,
        message=message,
        timestamp=timestamp,
        token=token,
        subscribe_url=subscribe_url,
    ), signed_text


def _check_certificate_url(url: str, topic_arn: str) -> None:
    """Require the SNS endpoint of the topic before any cache lookup or HTTP request."""
    arn = _TOPIC_ARN.fullmatch(topic_arn)
    if arn is None or len(arn[2]) > 63:
        raise InvalidMessageError("TopicArn is not an SNS topic ARN")
    region = arn[2]
    partition = aws_partition(region)
    if partition is None or partition["name"] != arn[1]:
        raise InvalidMessageError("TopicArn region and partition disagree")
    # Limit certificate fetches to the supported SNS domains.
    if partition["dnsSuffix"] not in (
        "amazonaws.com",
        "amazonaws.com.cn",
        "amazonaws.eu",
    ):
        raise InvalidMessageError("unsupported SNS partition")
    endpoint = resolve(EndpointParams(Region=region)).url
    # An exact prefix including the slash excludes ports, user info, and host suffixes.
    prefix = endpoint.rstrip("/") + "/"
    if not url.startswith(prefix) or not _PEM_FILENAME.fullmatch(url[len(prefix) :]):
        raise InvalidMessageError(
            "SigningCertURL does not match the topic's SNS endpoint"
        )


def _parse(body: str | bytes, topic_arns: frozenset[str] | None) -> _Unverified:
    """The message in the body, if it is from one of the topics, and what is needed to verify it."""
    try:
        data = json.loads(body)
    except (ValueError, RecursionError) as error:
        raise InvalidMessageError("the body is not valid JSON") from error
    if not isinstance(data, dict):
        raise InvalidMessageError("the body is not an SNS message")

    message, signed_text = _message(data)
    if topic_arns is not None and message["topic_arn"] not in topic_arns:
        raise InvalidMessageError("the message is from another topic")
    version = _string(data, "SignatureVersion")
    if version not in ("1", "2"):
        raise InvalidMessageError("unknown SignatureVersion")
    certificate_url = _string(data, "SigningCertURL")
    _check_certificate_url(certificate_url, message["topic_arn"])
    try:
        signature = base64.b64decode(_string(data, "Signature"), validate=True)
    except ValueError as error:
        raise InvalidMessageError("Signature is not base64") from error
    if not signature:
        raise InvalidMessageError("Signature is not base64")
    return _Unverified(
        message=message,
        signed_text=signed_text,
        signature=signature,
        algorithm=hashes.SHA1() if version == "1" else hashes.SHA256(),
        certificate_url=certificate_url,
    )


@dataclass(frozen=True)
class _SigningKey:
    key: rsa.RSAPublicKey
    expires_at: datetime.datetime


def _check_status(response: Response) -> None:
    if response.status == 404:
        raise InvalidMessageError("the certificate does not exist")
    # raise_for_status would let a redirect through.
    if response.status != 200:
        raise StatusCodeError(response)


def _append(content: bytearray, chunk: bytes) -> None:
    if len(content) + len(chunk) > _MAX_CERTIFICATE_SIZE:
        raise InvalidMessageError("the certificate is too big")
    content.extend(chunk)


def _certificate_names(url: str) -> list[str]:
    """The names a signing certificate can have in the region of its URL.

    They are not the host of the URL. The SDK for Java has a list of them, by region."""
    region, _, domain = (
        url.removeprefix("https://sns.").partition("/")[0].partition(".")
    )
    names = [
        f"sns.{domain}",
        f"sns-signing.{region}.{domain}",
        f"sns-{region}.{domain}",
    ]
    if region.startswith("us-gov-"):
        names.append(f"sns-us-gov-west-1.{domain}")
    return names


def _signing_key(content: bytes, url: str) -> _SigningKey:
    """The key in a downloaded certificate, if it is one of SNS and valid now.

    This checks the signing identity and validity dates. Trust in the download
    relies on TLS authentication of the regional SNS endpoint."""
    try:
        certificate = x509.load_pem_x509_certificate(content)
        names = certificate.extensions.get_extension_for_class(
            x509.SubjectAlternativeName
        ).value.get_values_for_type(x509.DNSName)
        key = certificate.public_key()
    except x509.ExtensionNotFound:
        raise InvalidMessageError("the certificate is not one of SNS") from None
    except ValueError as error:
        raise InvalidMessageError("the certificate can't be read") from error
    if not any(name in names for name in _certificate_names(url)):
        raise InvalidMessageError("the certificate is not one of SNS")
    now = datetime.datetime.now(datetime.UTC)
    if not certificate.not_valid_before_utc <= now <= certificate.not_valid_after_utc:
        raise InvalidMessageError("the certificate is expired or not valid yet")
    if not isinstance(key, rsa.RSAPublicKey):
        raise InvalidMessageError("the certificate has no RSA key")
    return _SigningKey(key, certificate.not_valid_after_utc)


def _kept(keys: dict[str, _SigningKey], url: str) -> rsa.RSAPublicKey | None:
    """The key of a certificate that was downloaded before, unless it has expired since."""
    found = keys.get(url)
    if found is None or found.expires_at < datetime.datetime.now(datetime.UTC):
        return None
    return found.key


def _keep(keys: dict[str, _SigningKey], url: str, key: _SigningKey) -> None:
    keys.pop(url, None)
    if len(keys) >= _MAX_KEYS:
        del keys[next(iter(keys))]
    keys[url] = key


def _verified(unverified: _Unverified, key: rsa.RSAPublicKey) -> SNSMessage:
    """The message, if the signature is right."""
    try:
        key.verify(
            unverified.signature,
            unverified.signed_text.encode(),
            padding.PKCS1v15(),
            unverified.algorithm,
        )
    except (InvalidSignature, ValueError) as error:
        raise InvalidMessageError("the signature is wrong") from error
    return unverified.message


class SNSMessageVerifier:
    """Verifies the messages SNS delivers to an HTTP(S) endpoint.

    Reuse a verifier to cache certificates across threads. Concurrent cache misses
    can download the same certificate independently.

    Args:
        topic_arns: The topics to accept messages from. With ``None``, a message from any topic passes, also
            from one that isn't yours, so check ``topic_arn`` yourself.
        http_handler: HTTP handler for downloading certificates. If not provided, creates a default handler.
            It has to check the TLS certificate of the host, as the default one does, and must not follow
            redirects. Custom handlers must honor Zapros's read and total timeouts.

    Raises:
        capo_sns.MissingDependencyError: ``cryptography`` isn't installed. ``capo-sns[message-verifier]``
            has it.
    """

    def __init__(
        self,
        *,
        topic_arns: list[str] | None,
        http_handler: BaseHandler | None = None,
    ) -> None:
        _require_cryptography()
        self._topic_arns = None if topic_arns is None else frozenset(topic_arns)
        self._http_handler = http_handler
        self._lock = threading.Lock()
        self._keys: dict[str, _SigningKey] = {}

    def parse_and_verify(self, body: str | bytes) -> SNSMessage:
        """Returns the message in the body of a request, if SNS sent it.

        SNS can deliver a message more than once, and anyone who has seen one can send it again. If that
        matters, remember the ``message_id`` of those you have handled.

        Args:
            body: The body of the request, as it arrived.

        Raises:
            capo_sns.errors.InvalidMessageError: The message isn't from SNS or not from one of the topics.
            zapros.ZaprosError: The certificate can't be downloaded now. The message may be real, so answer
                with a 5xx status, and SNS sends it again.
        """
        unverified = _parse(body, self._topic_arns)
        return _verified(unverified, self._key(unverified.certificate_url))

    def _key(self, url: str) -> rsa.RSAPublicKey:
        with self._lock:
            key = _kept(self._keys, url)
        if key is not None:
            return key

        signing_key = self._download(url)
        with self._lock:
            _keep(self._keys, url, signing_key)
        return signing_key.key

    def _download(self, url: str) -> _SigningKey:
        client = Client(self._http_handler)
        try:
            return _signing_key(self._get(client, url), url)
        finally:
            if self._http_handler is None:
                client.close()

    def _get(self, client: Client, url: str) -> bytes:
        content = bytearray()
        with client.stream(
            "GET",
            url,
            context={
                "timeouts": {"total": _DOWNLOAD_TIMEOUT, "read": _DOWNLOAD_TIMEOUT}
            },
        ) as response:
            _check_status(response)
            for chunk in response.iter_bytes():
                _append(content, chunk)
        return bytes(content)


class AsyncSNSMessageVerifier:
    """Verifies the messages SNS delivers to an HTTP(S) endpoint.

    Reuse a verifier to cache certificates across threads. Concurrent cache misses
    can download the same certificate independently.

    Args:
        topic_arns: The topics to accept messages from. With ``None``, a message from any topic passes, also
            from one that isn't yours, so check ``topic_arn`` yourself.
        http_handler: HTTP handler for downloading certificates. If not provided, creates a default handler.
            It has to check the TLS certificate of the host, as the default one does, and must not follow
            redirects. Custom handlers must honor Zapros's read and total timeouts.

    Raises:
        capo_sns.MissingDependencyError: ``cryptography`` isn't installed. ``capo-sns[message-verifier]``
            has it.
    """

    def __init__(
        self,
        *,
        topic_arns: list[str] | None,
        http_handler: AsyncBaseHandler | None = None,
    ) -> None:
        _require_cryptography()
        self._topic_arns = None if topic_arns is None else frozenset(topic_arns)
        self._http_handler = http_handler
        self._lock = threading.Lock()
        self._keys: dict[str, _SigningKey] = {}

    async def parse_and_verify(self, body: str | bytes) -> SNSMessage:
        """Returns the message in the body of a request, if SNS sent it.

        SNS can deliver a message more than once, and anyone who has seen one can send it again. If that
        matters, remember the ``message_id`` of those you have handled.

        Args:
            body: The body of the request, as it arrived.

        Raises:
            capo_sns.errors.InvalidMessageError: The message isn't from SNS or not from one of the topics.
            zapros.ZaprosError: The certificate can't be downloaded now. The message may be real, so answer
                with a 5xx status, and SNS sends it again.
        """
        unverified = _parse(body, self._topic_arns)
        return _verified(unverified, await self._key(unverified.certificate_url))

    async def _key(self, url: str) -> rsa.RSAPublicKey:
        with self._lock:
            key = _kept(self._keys, url)
        if key is not None:
            return key

        signing_key = await self._download(url)
        with self._lock:
            _keep(self._keys, url, signing_key)
        return signing_key.key

    async def _download(self, url: str) -> _SigningKey:
        client = AsyncClient(self._http_handler)
        try:
            return _signing_key(await self._get(client, url), url)
        finally:
            if self._http_handler is None:
                await client.aclose()

    async def _get(self, client: AsyncClient, url: str) -> bytes:
        content = bytearray()
        async with client.stream(
            "GET",
            url,
            context={
                "timeouts": {"total": _DOWNLOAD_TIMEOUT, "read": _DOWNLOAD_TIMEOUT}
            },
        ) as response:
            _check_status(response)
            async for chunk in response.async_iter_bytes():
                _append(content, chunk)
        return bytes(content)
