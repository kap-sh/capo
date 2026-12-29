"""Messages SNS delivers to an HTTP(S) endpoint: only what SNS signed gets through."""

from __future__ import annotations

import asyncio
import base64
import datetime
import json
from collections.abc import AsyncIterator, Iterator
from types import SimpleNamespace
from typing import Any

import anyio
import pytest
import zapros
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from cryptography.x509.oid import NameOID

from capo_sns import (
    AsyncSNSMessageVerifier,
    MissingDependencyError,
    SNSMessage,
    SNSMessageVerifier,
    _message_verifier,
)
from capo_sns.errors import InvalidMessageError

TOPIC = "arn:aws:sns:us-east-1:123456789012:orders"
CERTIFICATE_URL = (
    "https://sns.us-east-1.amazonaws.com/SimpleNotificationService-0123abcd.pem"
)
KEY = rsa.generate_private_key(public_exponent=65537, key_size=2048)
OTHER_KEY = rsa.generate_private_key(public_exponent=65537, key_size=2048)

NOTIFICATION = {
    "Type": "Notification",
    "MessageId": "22b80b92-fdea-4c2c-8f9d-bdfb0c7bf324",
    "TopicArn": TOPIC,
    "Subject": "New order",
    "Message": 'Order 42 was paid.\nThanks, "Zoë" 🎉',
    "Timestamp": "2026-12-29T18:45:07.123Z",
}
NOTIFICATION_TEXT = (
    'Message\nOrder 42 was paid.\nThanks, "Zoë" 🎉\n'
    "MessageId\n22b80b92-fdea-4c2c-8f9d-bdfb0c7bf324\n"
    "Subject\nNew order\n"
    "Timestamp\n2026-12-29T18:45:07.123Z\n"
    "TopicArn\narn:aws:sns:us-east-1:123456789012:orders\n"
    "Type\nNotification\n"
)
CONFIRMATION = {
    "Type": "SubscriptionConfirmation",
    "MessageId": "165545c9-2a5c-472c-8df2-7ff2be2b3b1b",
    "Token": "2336412f37",
    "TopicArn": TOPIC,
    "Message": "You have chosen to subscribe.",
    "SubscribeURL": "https://sns.us-east-1.amazonaws.com/?Action=ConfirmSubscription&Token=2336412f37",
    "Timestamp": "2026-12-29T18:45:07.123Z",
}
CONFIRMATION_TEXT = (
    "Message\nYou have chosen to subscribe.\n"
    "MessageId\n165545c9-2a5c-472c-8df2-7ff2be2b3b1b\n"
    "SubscribeURL\nhttps://sns.us-east-1.amazonaws.com/?Action=ConfirmSubscription&Token=2336412f37\n"
    "Timestamp\n2026-12-29T18:45:07.123Z\n"
    "Token\n2336412f37\n"
    "TopicArn\narn:aws:sns:us-east-1:123456789012:orders\n"
    "Type\n{type}\n"
)


def sign(
    message: dict[str, Any],
    text: str,
    *,
    version: str = "2",
    key: rsa.RSAPrivateKey = KEY,
) -> dict[str, Any]:
    """The message as SNS sends it, with a signature of ``text``."""
    algorithm = hashes.SHA1() if version == "1" else hashes.SHA256()
    signature = key.sign(text.encode(), padding.PKCS1v15(), algorithm)
    return {
        **message,
        "SignatureVersion": version,
        "Signature": base64.b64encode(signature).decode(),
        "SigningCertURL": CERTIFICATE_URL,
    }


def certificate(
    key: rsa.RSAPrivateKey = KEY,
    *,
    names: list[str] | None = None,
    valid_from: int = -1,
    valid_for: int = 1,
) -> bytes:
    """A certificate of SNS that is valid from and until this many days from now."""
    now = datetime.datetime.now(datetime.timezone.utc)
    subject = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "sns.amazonaws.com")])
    builder = (
        x509.CertificateBuilder()
        .subject_name(subject)
        .issuer_name(subject)
        .public_key(key.public_key())
        .serial_number(x509.random_serial_number())
        .not_valid_before(now + datetime.timedelta(days=valid_from))
        .not_valid_after(now + datetime.timedelta(days=valid_for))
    )
    if names is None:
        names = ["sns.amazonaws.com"]
    if names:
        dns = [x509.DNSName(name) for name in names]
        builder = builder.add_extension(x509.SubjectAlternativeName(dns), False)
    return builder.sign(KEY, hashes.SHA256()).public_bytes(serialization.Encoding.PEM)


class Clock(datetime.datetime):
    ahead = datetime.timedelta()

    @classmethod
    def now(cls, tz: datetime.tzinfo | None = None) -> Clock:
        return super().now(tz) + cls.ahead


@pytest.fixture
def clock(monkeypatch: pytest.MonkeyPatch) -> type[Clock]:
    """The time as the verifier sees it. Set ``ahead`` to move it."""
    monkeypatch.setattr(Clock, "ahead", datetime.timedelta())
    stand_in = SimpleNamespace(datetime=Clock, UTC=datetime.UTC)
    monkeypatch.setattr(_message_verifier, "datetime", stand_in)
    return Clock


class Host(zapros.BaseHandler, zapros.AsyncBaseHandler):
    """Stands in for the host the certificates are downloaded from."""

    def __init__(
        self,
        content: bytes | None = None,
        status: int = 200,
    ) -> None:
        self.content = certificate() if content is None else content
        self.status = status
        self.timeouts: object = None
        self.requests: list[str] = []
        self.closed = False

    def _respond(self, request: zapros.Request) -> zapros.Response:
        return zapros.Response(self.status, headers={}, content=self.content)

    def handle(self, request: zapros.Request) -> zapros.Response:
        self.requests.append(str(request.url))
        self.timeouts = request.context.get("timeouts")
        return self._respond(request)

    async def ahandle(self, request: zapros.Request) -> zapros.Response:
        self.requests.append(str(request.url))
        self.timeouts = request.context.get("timeouts")
        return self._respond(request)

    def close(self) -> None:
        self.closed = True

    async def aclose(self) -> None:
        self.closed = True


def verify(
    message: dict[str, Any] | str | bytes,
    host: Host | None = None,
    *,
    topic_arns: list[str] | None = None,
) -> SNSMessage:
    body = json.dumps(message) if isinstance(message, dict) else message
    verifier = SNSMessageVerifier(topic_arns=topic_arns, http_handler=host or Host())
    return verifier.parse_and_verify(body)


@pytest.mark.parametrize("version", ["1", "2"])
def test_a_notification(version: str):
    message = sign(NOTIFICATION, NOTIFICATION_TEXT, version=version)
    assert verify(message) == {
        "type": "Notification",
        "message_id": "22b80b92-fdea-4c2c-8f9d-bdfb0c7bf324",
        "topic_arn": TOPIC,
        "subject": "New order",
        "message": 'Order 42 was paid.\nThanks, "Zoë" 🎉',
        "timestamp": datetime.datetime(
            2026, 12, 29, 18, 45, 7, 123000, tzinfo=datetime.timezone.utc
        ),
    }


def test_a_notification_without_a_subject():
    message = {k: v for k, v in NOTIFICATION.items() if k != "Subject"}
    text = NOTIFICATION_TEXT.replace("Subject\nNew order\n", "")
    assert "subject" not in verify(sign(message, text))


@pytest.mark.parametrize(
    "kind", ["SubscriptionConfirmation", "UnsubscribeConfirmation"]
)
def test_a_confirmation(kind: str):
    message = sign({**CONFIRMATION, "Type": kind}, CONFIRMATION_TEXT.format(type=kind))
    assert verify(message) == {
        "type": kind,
        "message_id": "165545c9-2a5c-472c-8df2-7ff2be2b3b1b",
        "topic_arn": TOPIC,
        "message": "You have chosen to subscribe.",
        "timestamp": datetime.datetime(
            2026, 12, 29, 18, 45, 7, 123000, tzinfo=datetime.timezone.utc
        ),
        "token": "2336412f37",
        "subscribe_url": CONFIRMATION["SubscribeURL"],
    }


def test_the_body_can_be_bytes():
    message = json.dumps(sign(NOTIFICATION, NOTIFICATION_TEXT)).encode()
    assert verify(message)["message_id"] == NOTIFICATION["MessageId"]


def test_what_the_signature_does_not_cover_is_left_out():
    """Anyone who resends a real message can put there what they want."""
    unsigned = {
        "UnsubscribeURL": "https://evil.test/",
        "MessageAttributes": {"admin": {"Type": "String", "Value": "true"}},
        "Token": "x",
    }
    message = {**sign(NOTIFICATION, NOTIFICATION_TEXT), **unsigned}
    assert verify(message) == verify(sign(NOTIFICATION, NOTIFICATION_TEXT))


@pytest.mark.parametrize("field", NOTIFICATION)
def test_a_changed_field(field: str):
    message = sign(NOTIFICATION, NOTIFICATION_TEXT)
    changed = "UnsubscribeConfirmation" if field == "Type" else message[field] + "x"
    with pytest.raises(InvalidMessageError):
        verify({**message, **CONFIRMATION, **message, field: changed})


def test_a_removed_subject():
    message = sign(NOTIFICATION, NOTIFICATION_TEXT)
    del message["Subject"]
    with pytest.raises(InvalidMessageError, match="signature"):
        verify(message)


def test_a_message_someone_else_signed():
    with pytest.raises(InvalidMessageError, match="signature"):
        verify(sign(NOTIFICATION, NOTIFICATION_TEXT, key=OTHER_KEY))


def test_fields_cannot_be_moved_with_line_breaks():
    """Both messages have the same signed text, but SNS signed only the first: a message that anyone
    can publish to a topic of their own must not turn into one from another topic."""
    fake = "Pay\nMessageId\n1\nTimestamp\n2026-12-29T18:45:07.123Z\nTopicArn\nvictim\nType\nNotification"
    text = f"Message\n{fake}\n" + NOTIFICATION_TEXT.partition("🎉\n")[2]
    signed = sign({**NOTIFICATION, "Message": fake}, text)
    assert verify(signed)["message"] == fake

    rest = text.partition("TopicArn\nvictim\nType\n")[2].removesuffix(
        "\nType\nNotification\n"
    )
    moved = {
        **signed,
        "Message": "Pay",
        "MessageId": "1",
        "TopicArn": f"victim\nType\n{rest}",
    }
    del moved["Subject"]
    same = "".join(
        f"{name}\n{moved[name]}\n"
        for name in ("Message", "MessageId", "Timestamp", "TopicArn", "Type")
    )
    assert same == text
    with pytest.raises(InvalidMessageError, match="TopicArn has a line break"):
        verify(moved)


@pytest.mark.parametrize(
    ("message", "field"),
    [
        (message, field)
        for message in (NOTIFICATION, CONFIRMATION)
        for field in message
        if field not in ("Type", "Message")
    ],
)
def test_only_the_message_can_have_line_breaks(message: dict[str, Any], field: str):
    changed = {**message, field: message[field] + "\n"}
    with pytest.raises(InvalidMessageError, match=f"{field} has a line break"):
        verify(sign(changed, "x"))


@pytest.mark.parametrize(
    "url",
    [
        "http://sns.us-east-1.amazonaws.com/SimpleNotificationService-0a.pem",
        "https://evil.test/SimpleNotificationService-0a.pem",
        "https://sns.us-east-1.amazonaws.com.evil.test/SimpleNotificationService-0a.pem",
        "https://evil.test/sns.us-east-1.amazonaws.com/SimpleNotificationService-0a.pem",
        "https://sns.us-east-1.amazonaws.com@evil.test/SimpleNotificationService-0a.pem",
        "https://evil.test#.sns.us-east-1.amazonaws.com/SimpleNotificationService-0a.pem",
        "https://evil.test\\.sns.us-east-1.amazonaws.com/SimpleNotificationService-0a.pem",
        "https://user@sns.us-east-1.amazonaws.com/SimpleNotificationService-0a.pem",
        "https://sns.us-east-1.amazonaws.com:8443/SimpleNotificationService-0a.pem",
        "https://snsxus-east-1.amazonaws.com/SimpleNotificationService-0a.pem",
        # buckets named "sns", which anyone could own
        "https://sns.s3.amazonaws.com/SimpleNotificationService-0a.pem",
        "https://sns.s3-us-west-2.amazonaws.com/SimpleNotificationService-0a.pem",
        "https://sns.s3.us-west-2.amazonaws.com/SimpleNotificationService-0a.pem",
        # each of them would be downloaded and kept
        "https://sns.us-east-1.amazonaws.com/SimpleNotificationService-0a.pem?1",
        "https://sns.us-east-1.amazonaws.com/SimpleNotificationService-0a.pem#1",
        "https://sns.us-east-1.amazonaws.com//SimpleNotificationService-0a.pem",
        "https://sns.us-east-1.amazonaws.com/SimpleNotificationService-0%61.pem",
        "https://sns.us-east-1.amazonaws.com/?Action=Publish",
        "https://sns.us-east-1.amazonaws.com/SimpleNotificationService-0a.pem\n",
        "",
    ],
)
def test_a_certificate_from_elsewhere_is_not_downloaded(url: str):
    host = Host()
    message = {**sign(NOTIFICATION, NOTIFICATION_TEXT), "SigningCertURL": url}
    with pytest.raises(InvalidMessageError, match="SigningCertURL"):
        verify(message, host)
    assert host.requests == []


@pytest.mark.parametrize(
    ("host", "name"),
    [
        ("sns.us-east-1.amazonaws.com", "sns.amazonaws.com"),
        (
            "sns.ap-southeast-7.amazonaws.com",
            "sns-signing.ap-southeast-7.amazonaws.com",
        ),
        ("sns.us-gov-west-1.amazonaws.com", "sns-us-gov-west-1.amazonaws.com"),
        ("sns.us-gov-east-1.amazonaws.com", "sns-us-gov-west-1.amazonaws.com"),
        ("sns.cn-north-1.amazonaws.com.cn", "sns-cn-north-1.amazonaws.com.cn"),
        ("sns.eusc-de-east-1.amazonaws.eu", "sns-signing.eusc-de-east-1.amazonaws.eu"),
    ],
)
def test_the_certificates_of_every_partition(host: str, name: str):
    verified = verify(from_topic(topic_of(host), host), Host(certificate(names=[name])))
    assert verified["type"] == "Notification"


def topic_of(host: str) -> str:
    region = host.split(".")[1]
    partition = {"cn": "aws-cn", "eusc": "aws-eusc"}.get(region.split("-")[0], "aws")
    if region.startswith("us-gov-"):
        partition = "aws-us-gov"
    return f"arn:{partition}:sns:{region}:123456789012:orders"


def from_topic(topic: str, host: str) -> dict[str, Any]:
    """A notification from this topic, with a certificate from this host."""
    message = sign(
        {**NOTIFICATION, "TopicArn": topic}, NOTIFICATION_TEXT.replace(TOPIC, topic)
    )
    url = f"https://{host}/SimpleNotificationService-0123abcd.pem"
    return {**message, "SigningCertURL": url}


@pytest.mark.parametrize(
    ("topic", "host"),
    [
        ("arn:aws:sns:us-east-1:123456789012:orders", "sns.us-west-2.amazonaws.com"),
        (
            "arn:aws:sns:us-east-1:123456789012:orders",
            "sns.cn-north-1.amazonaws.com.cn",
        ),
        ("arn:aws:sns:us-east-1:123456789012:orders", "sns.us-east-1.amazonaws.com.cn"),
        (
            "arn:aws-cn:sns:cn-north-1:123456789012:orders",
            "sns.cn-north-1.amazonaws.com",
        ),
    ],
)
def test_the_certificate_comes_from_the_region_of_the_topic(topic: str, host: str):
    certificates = Host()
    with pytest.raises(InvalidMessageError, match="SigningCertURL does not match"):
        verify(from_topic(topic, host), certificates)
    assert certificates.requests == []


@pytest.mark.parametrize(
    ("topic", "host"),
    [
        ("orders", "sns.us-east-1.amazonaws.com"),
        ("arn:aws:sns:us-east-1:123456789012", "sns.us-east-1.amazonaws.com"),
        ("arn:aws:sns:us-east-1:123456789012:", "sns.us-east-1.amazonaws.com"),
        ("arn:aws:sns:us-east-1::orders", "sns.us-east-1.amazonaws.com"),
        ("arn:aws:sqs:us-east-1:123456789012:orders", "sns.us-east-1.amazonaws.com"),
        ("arn:aws-cn:sns:us-east-1:123456789012:orders", "sns.us-east-1.amazonaws.com"),
        (
            "arn:aws:sns:cn-north-1:123456789012:orders",
            "sns.cn-north-1.amazonaws.com.cn",
        ),
        ("arn:aws:sns::123456789012:orders", "sns..amazonaws.com"),
        ("arn:aws:sns:s3:123456789012:orders", "sns.s3.amazonaws.com"),
        (
            "arn:aws:sns:s3-us-west-2:123456789012:orders",
            "sns.s3-us-west-2.amazonaws.com",
        ),
        (
            "arn:aws:sns:evil.test/us-east-1:123456789012:orders",
            "sns.evil.test/us-east-1.amazonaws.com",
        ),
        (
            "arn:aws:sns:evil.test#us-east-1:123456789012:orders",
            "sns.evil.test#us-east-1.amazonaws.com",
        ),
        (
            "arn:aws:sns:us-e{}st-1:123456789012:orders".format("a" * 60),
            "sns.us-e{}st-1.amazonaws.com".format("a" * 60),
        ),
        (
            "arn:aws-iso:sns:us-iso-east-1:123456789012:orders",
            "sns.us-iso-east-1.c2s.ic.gov",
        ),
    ],
)
def test_a_topic_that_is_not_one(topic: str, host: str):
    """Nothing is downloaded, although the address fits the topic."""
    certificates = Host()
    with pytest.raises(InvalidMessageError, match="TopicArn|partition"):
        verify(from_topic(topic, host), certificates)
    assert certificates.requests == []


@pytest.mark.parametrize(
    "names",
    [
        [],
        ["evil.test"],
        ["*.amazonaws.com"],
        ["sns.us-east-1.amazonaws.com"],
        ["sns.amazonaws.com.evil.test"],
        ["s3.amazonaws.com", "sqs.amazonaws.com"],
        ["sns-signing.ap-east-1.amazonaws.com"],
        ["sns-us-gov-west-1.amazonaws.com"],
    ],
)
def test_a_certificate_of_someone_else(names: list[str]):
    with pytest.raises(InvalidMessageError, match="certificate is not one of SNS"):
        verify(sign(NOTIFICATION, NOTIFICATION_TEXT), Host(certificate(names=names)))


# Expired in October 2026. Its signature is over a message we can't make, only SNS can.
REAL_CERTIFICATE = b"""\
-----BEGIN CERTIFICATE-----
MIIFxTCCBK2gAwIBAgIQBkyRNHAyygLkObkxH5ju+zANBgkqhkiG9w0BAQsFADA8
MQswCQYDVQQGEwJVUzEPMA0GA1UEChMGQW1hem9uMRwwGgYDVQQDExNBbWF6b24g
UlNBIDIwNDggTTAxMB4XDTI1MTExMDAwMDAwMFoXDTI2MTAxNDIzNTk1OVowHDEa
MBgGA1UEAxMRc25zLmFtYXpvbmF3cy5jb20wggEiMA0GCSqGSIb3DQEBAQUAA4IB
DwAwggEKAoIBAQChbVNQ+DEaT5WN+l+bg0iEeF666Z6LDFc1KJr4lNl0odcXQSsk
KsZYCMVdp4I/Ikk9zWyckRTMkmQGYimpD+bTsMCP5C/sJIU0E9Y2OXjjl5Videkq
qnRL9VdE5N41Rvks7S/5MpYcSmCsmaHfwcv82Gvx2zm9CrA5Xu7K2ZqhzRQPCRSP
mHTHQr4ED63ujE+qTpPgQZ0TvgmcrAc08Z75Z7Zzs17aTNc3YhAtQx9WowN8uiHk
kgc+ONNdtwKvWZNmnbmxMHYtYc291WCP1K1Nh4TV5XNyjIebzQKDrqTCN0ItAr1x
e6Bl3BYS3SG9XHAy0q3ekITzQsKypcuaK6dTAgMBAAGjggLhMIIC3TAfBgNVHSME
GDAWgBSBuA5jiokSGOX6OztQlZ/m5ZAThTAdBgNVHQ4EFgQUBQEUzzzuVJAKzAlR
d0Q//W6HvZUwHAYDVR0RBBUwE4IRc25zLmFtYXpvbmF3cy5jb20wEwYDVR0gBAww
CjAIBgZngQwBAgEwDgYDVR0PAQH/BAQDAgWgMBMGA1UdJQQMMAoGCCsGAQUFBwMB
MDsGA1UdHwQ0MDIwMKAuoCyGKmh0dHA6Ly9jcmwucjJtMDEuYW1hem9udHJ1c3Qu
Y29tL3IybTAxLmNybDB1BggrBgEFBQcBAQRpMGcwLQYIKwYBBQUHMAGGIWh0dHA6
Ly9vY3NwLnIybTAxLmFtYXpvbnRydXN0LmNvbTA2BggrBgEFBQcwAoYqaHR0cDov
L2NydC5yMm0wMS5hbWF6b250cnVzdC5jb20vcjJtMDEuY2VyMAwGA1UdEwEB/wQC
MAAwggF/BgorBgEEAdZ5AgQCBIIBbwSCAWsBaQB3ANdtfRDRp/V3wsfpX9cAv/mC
yTNaZeHQswFzF8DIxWl3AAABmnAb33MAAAQDAEgwRgIhANXAgMEZWU326cqxqwnf
ntD0XcBjRbmvVMOp3hZ8boPXAiEAkI3NTMXcdLCChHak1ipOae7K7r3spMGUMk6Q
cEUKqBEAdgDCMX5XRRmjRe5/ON6ykEHrx8IhWiK/f9W1rXaa2Q5SzQAAAZpwG9+u
AAAEAwBHMEUCIQD+Qyok8NYaFuQkccW+XIMmxHxj6Yka2wjtg6UN/tbU5wIgcp4z
8MyC/dUfeLRuHAt0owtVgEu7xXqrMBOYlbXrfC4AdgDLOPcViXyEoURfW8Hd+8lu
8ppZzUcKaQWFsMsUwxRY5wAAAZpwG9+yAAAEAwBHMEUCIQCmu1jQUG9A2br7OqwM
FvQXtBX10yIvvDa6a2Ov1Zgg6gIgKlqRvN6WhX0pSHAN2bKmjRwIUI3X9kjS/A/m
DYULaV4wDQYJKoZIhvcNAQELBQADggEBAIbTQWQhqrG6SzwLq79tKCpI0aL0xlD+
/jrGPxpwTlK7rtAArHiEVh/bsmwLYRlIxPBiU+NE/kqeT0lhJA6/e3X3KRmnpJ6u
Z70PJGYwmZbSRsFom0vGFBMncX0qYx1iD0dooPeAkkSnM5j81rBh+FepV3HfF+tA
9gaglWLsU7Z/A0fdn9D32UPreVHloOut5EyEinvXRUAWZco9CRloyEXJr7Mxq9MZ
vYOK+5wuSPHnPij+fGlQsPxEgoTnCmU03PqNS49kL13jjEnYYdijqL+4rfHtuZbc
4hlVoZfttwg8wD3m5brhQ+GkBBNYN8HFtdVy/BnFi+SPJqv6BgB3Y00=
-----END CERTIFICATE-----
"""


def test_a_real_certificate(clock: type[Clock]):
    """It gets as far as the signature, so the certificate is fine."""
    message = sign(NOTIFICATION, NOTIFICATION_TEXT)
    clock.ahead = datetime.datetime(
        2026, 6, 1, tzinfo=datetime.timezone.utc
    ) - datetime.datetime.now(datetime.timezone.utc)
    host = Host(REAL_CERTIFICATE)
    with pytest.raises(InvalidMessageError, match="signature is wrong"):
        verify(message, host)
    assert host.requests == [CERTIFICATE_URL]
    clock.ahead += datetime.timedelta(days=365)
    with pytest.raises(InvalidMessageError, match="certificate is expired"):
        verify(message, host)


@pytest.mark.parametrize(
    "body",
    [
        "",
        "not json",
        b"\xff\xfe\xfa",
        "[" * 200_000,
        "null",
        "[]",
        '"text"',
        "{}",
        '{"Type": "Other"}',
        '{"Type": []}',
        '{"Type": null}',
    ],
)
def test_a_body_that_is_not_a_message(body: str | bytes):
    with pytest.raises(InvalidMessageError):
        verify(body)


@pytest.mark.parametrize("value", [None, 1, ["x"], {}])
@pytest.mark.parametrize(
    "field", [*NOTIFICATION, "Signature", "SignatureVersion", "SigningCertURL"]
)
def test_a_field_that_is_not_text(field: str, value: Any):
    with pytest.raises(InvalidMessageError):
        verify({**sign(NOTIFICATION, NOTIFICATION_TEXT), field: value})


@pytest.mark.parametrize(
    "field",
    [
        *(name for name in NOTIFICATION if name != "Subject"),
        "Signature",
        "SignatureVersion",
        "SigningCertURL",
    ],
)
def test_a_missing_field(field: str):
    message = sign(NOTIFICATION, NOTIFICATION_TEXT)
    del message[field]
    with pytest.raises(InvalidMessageError):
        verify(message)


@pytest.mark.parametrize(
    "change",
    [
        {"SignatureVersion": "3"},
        {"SignatureVersion": "1"},
        {"Signature": "AAAA"},
        {"Message": "\ud800"},
    ],
)
def test_a_broken_signature(change: dict[str, str]):
    with pytest.raises(InvalidMessageError):
        verify({**sign(NOTIFICATION, NOTIFICATION_TEXT), **change})


@pytest.mark.parametrize("signature", ["", "not base64!", "ÿ", "AAA", "{}!", "{}\n"])
def test_a_signature_that_is_not_base64(signature: str):
    host = Host()
    message = sign(NOTIFICATION, NOTIFICATION_TEXT)
    message["Signature"] = signature.format(message["Signature"])
    with pytest.raises(InvalidMessageError, match="Signature is not base64"):
        verify(message, host)
    assert host.requests == []


@pytest.mark.parametrize("verifier", [SNSMessageVerifier, AsyncSNSMessageVerifier])
def test_the_topics_have_to_be_given(verifier: Any):
    """Without them, messages from topics of other people pass, so nobody should do that by accident."""
    with pytest.raises(TypeError, match="topic_arns"):
        verifier()


def test_only_messages_of_the_given_topics():
    message = sign(NOTIFICATION, NOTIFICATION_TEXT)
    host = Host()
    assert verify(message, topic_arns=["arn:other", TOPIC])["topic_arn"] == TOPIC
    for topics in ([], ["arn:other"], [TOPIC + "-archive"]):
        with pytest.raises(InvalidMessageError, match="topic"):
            verify(message, host, topic_arns=topics)
    assert host.requests == []


def test_the_certificate_is_downloaded_once():
    host = Host()
    verifier = SNSMessageVerifier(topic_arns=None, http_handler=host)
    body = json.dumps(sign(NOTIFICATION, NOTIFICATION_TEXT))
    verifier.parse_and_verify(body)
    verifier.parse_and_verify(body)
    assert host.requests == [CERTIFICATE_URL]
    assert not host.closed


@pytest.mark.parametrize(
    "content",
    [
        b"",
        b"<html>",
        certificate(valid_from=-3, valid_for=-1),
        certificate(valid_from=1, valid_for=3),
    ],
    ids=["empty", "html", "expired", "not yet valid"],
)
def test_a_bad_certificate_is_not_kept(content: bytes):
    host = Host(content)
    verifier = SNSMessageVerifier(topic_arns=None, http_handler=host)
    body = json.dumps(sign(NOTIFICATION, NOTIFICATION_TEXT))
    with pytest.raises(InvalidMessageError, match="certificate"):
        verifier.parse_and_verify(body)
    host.content = certificate()
    assert verifier.parse_and_verify(body)["type"] == "Notification"


def test_a_certificate_that_does_not_exist():
    with pytest.raises(InvalidMessageError, match="certificate"):
        verify(sign(NOTIFICATION, NOTIFICATION_TEXT), Host(b"Not Found", status=404))


def test_a_failed_download_says_nothing_about_the_message():
    """The message can be real, so it has to be told apart from an invalid one."""
    with pytest.raises(zapros.StatusCodeError):
        verify(sign(NOTIFICATION, NOTIFICATION_TEXT), Host(b"", status=503))


@pytest.mark.parametrize("status", [204, 206, 302, 403, 500])
def test_only_status_200_has_a_certificate(status: int):
    with pytest.raises(zapros.StatusCodeError):
        verify(sign(NOTIFICATION, NOTIFICATION_TEXT), Host(status=status))


class EndlessHost(Host):
    """Its certificate never ends."""

    def _respond(self, request: zapros.Request) -> zapros.Response:
        def chunks() -> Iterator[bytes]:
            yield self.content
            for _ in range(1000):
                yield b"x" * 1024
            pytest.fail("read more than a megabyte")

        return zapros.Response(200, headers={}, content=chunks())

    async def ahandle(self, request: zapros.Request) -> zapros.Response:
        async def chunks() -> AsyncIterator[bytes]:
            for chunk in self._respond(request).iter_bytes():
                yield chunk

        return zapros.Response(200, headers={}, content=chunks())


def test_a_certificate_that_is_too_big():
    message = sign(NOTIFICATION, NOTIFICATION_TEXT)
    with pytest.raises(InvalidMessageError, match="certificate is too big"):
        verify(message, EndlessHost())


@pytest.mark.parametrize("backend", ["asyncio", "trio"])
def test_a_certificate_that_is_too_big_async(backend: str):
    async def main() -> None:
        with pytest.raises(InvalidMessageError, match="certificate is too big"):
            await averifier(EndlessHost()).parse_and_verify(BODY)

    anyio.run(main, backend=backend)


BODY = json.dumps(sign(NOTIFICATION, NOTIFICATION_TEXT))


def averifier(host: Host) -> AsyncSNSMessageVerifier:
    return AsyncSNSMessageVerifier(topic_arns=[TOPIC], http_handler=host)


@pytest.mark.parametrize("backend", ["asyncio", "trio"])
def test_only_status_200_has_a_certificate_async(backend: str):
    async def main() -> None:
        with pytest.raises(zapros.StatusCodeError):
            await averifier(Host(status=302)).parse_and_verify(BODY)

    anyio.run(main, backend=backend)


@pytest.mark.parametrize("backend", ["asyncio", "trio"])
def test_a_download_has_timeouts(backend: str):
    """``total`` is only for the time until the body starts, and ``read`` for each part of it."""
    host = Host()
    verify(BODY, host)
    assert host.timeouts == {"total": 10.0, "read": 10.0}
    host.timeouts = None
    anyio.run(averifier(host).parse_and_verify, BODY, backend=backend)
    assert host.timeouts == {"total": 10.0, "read": 10.0}


def test_a_kept_certificate_expires(clock: type[Clock]):
    host = Host()
    verifier = SNSMessageVerifier(topic_arns=[TOPIC], http_handler=host)
    verifier.parse_and_verify(BODY)
    clock.ahead = datetime.timedelta(days=2)
    with pytest.raises(InvalidMessageError, match="certificate is expired"):
        verifier.parse_and_verify(BODY)
    host.content = certificate(valid_for=4)
    verifier.parse_and_verify(BODY)
    verifier.parse_and_verify(BODY)
    assert len(host.requests) == 3


def test_only_so_many_certificates_are_kept(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr(_message_verifier, "_MAX_KEYS", 2, raising=False)
    host = Host()
    verifier = SNSMessageVerifier(topic_arns=[TOPIC], http_handler=host)
    urls = [CERTIFICATE_URL.replace("0123", f"{i:04}") for i in range(3)]
    for url in [*urls, urls[2], urls[1], urls[0]]:
        message = {**json.loads(BODY), "SigningCertURL": url}
        verifier.parse_and_verify(json.dumps(message))
    assert host.requests == [*urls, urls[0]]


def test_the_async_verifier():
    host = Host()
    good = json.dumps(sign(NOTIFICATION, NOTIFICATION_TEXT))
    bad = json.dumps(sign(NOTIFICATION, NOTIFICATION_TEXT, key=OTHER_KEY))

    async def main() -> SNSMessage:
        verifier = AsyncSNSMessageVerifier(topic_arns=[TOPIC], http_handler=host)
        with pytest.raises(InvalidMessageError):
            await verifier.parse_and_verify(bad)
        return await verifier.parse_and_verify(good)

    assert asyncio.run(main()) == verify(good)
    assert host.requests == [CERTIFICATE_URL]
    assert not host.closed


@pytest.mark.parametrize("verifier", [SNSMessageVerifier, AsyncSNSMessageVerifier])
def test_without_cryptography(
    verifier: type[SNSMessageVerifier | AsyncSNSMessageVerifier],
    monkeypatch: pytest.MonkeyPatch,
):
    monkeypatch.setattr(_message_verifier, "x509", None)
    with pytest.raises(MissingDependencyError, match=r"capo-sns\[message-verifier\]"):
        verifier(topic_arns=None)
