"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#WebhookHmacAuthConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridgev2.types.webhook_delimiter
    import capo_eventbridgev2.types.webhook_header_name
    import capo_eventbridgev2.types.webhook_hmac_algorithm
    import capo_eventbridgev2.types.webhook_hmac_encoding
    import capo_eventbridgev2.types.webhook_secret_encoding
    import capo_eventbridgev2.types.webhook_secret_value
    import capo_eventbridgev2.types.webhook_signature_prefix
    import capo_eventbridgev2.types.webhook_signed_message_composition
    import capo_eventbridgev2.types.webhook_timestamp_prefix
    import capo_eventbridgev2.types.webhook_timestamp_tolerance_in_seconds


class WebhookHmacAuthConfiguration(TypedDict, closed=True):
    algorithm: "capo_eventbridgev2.types.webhook_hmac_algorithm.WebhookHmacAlgorithm"
    """<p>The hash algorithm the provider uses to compute the signature.</p>"""
    encoding: "capo_eventbridgev2.types.webhook_hmac_encoding.WebhookHmacEncoding"
    """<p>How the provider encodes the signature in the header.</p>"""
    signature_http_header: (
        "capo_eventbridgev2.types.webhook_header_name.WebhookHeaderName"
    )
    """<p>The name of the header that carries the signature, for example X-Hub-Signature-256. When TimestampHttpHeader names the same header, Delimiter, SignaturePrefix and TimestampPrefix are all required. Reserved names are rejected, as described on StaticTokenAuthConfiguration's TokenHttpHeader.</p>"""
    signature_prefix: NotRequired[
        "capo_eventbridgev2.types.webhook_signature_prefix.WebhookSignaturePrefix"
    ]
    """<p>The text that precedes the signature in the header value, for example sha256=. Required when TimestampHttpHeader is the same header as SignatureHttpHeader.</p>"""
    delimiter: NotRequired[
        "capo_eventbridgev2.types.webhook_delimiter.WebhookDelimiter"
    ]
    """<p>The separator between parts of the signature header value, for example a comma for a header value of t=1727816400,v1=&lt;signature&gt;, or a space when the header carries several signatures. Required when TimestampHttpHeader is the same header as SignatureHttpHeader.</p>"""
    timestamp_http_header: NotRequired[
        "capo_eventbridgev2.types.webhook_header_name.WebhookHeaderName"
    ]
    """<p>The name of the header that carries the request timestamp. Required when SignedMessageComposition is TIMESTAMP_DOT_BODY or MESSAGE_ID_DOT_TIMESTAMP_DOT_BODY, or when TimestampToleranceInSeconds is set. Not allowed when SignedMessageComposition is BODY, because BODY does not sign the timestamp. Reserved names are rejected, as described on StaticTokenAuthConfiguration's TokenHttpHeader.</p>"""
    timestamp_prefix: NotRequired[
        "capo_eventbridgev2.types.webhook_timestamp_prefix.WebhookTimestampPrefix"
    ]
    """<p>The text that precedes the timestamp in the header value, for example t=. Required when TimestampHttpHeader is the same header as SignatureHttpHeader.</p>"""
    timestamp_tolerance_in_seconds: NotRequired[
        "capo_eventbridgev2.types.webhook_timestamp_tolerance_in_seconds.WebhookTimestampToleranceInSeconds"
    ]
    """<p>The maximum difference, in seconds, allowed between the request timestamp and the time EventBridge receives the request. Requests outside this window are rejected. The default is 300 seconds. Requires TimestampHttpHeader. Not allowed when SignedMessageComposition is BODY, because BODY does not sign the timestamp.</p>"""
    message_id_http_header: NotRequired[
        "capo_eventbridgev2.types.webhook_header_name.WebhookHeaderName"
    ]
    """<p>The name of the header that carries the message ID. Required when SignedMessageComposition is MESSAGE_ID_DOT_TIMESTAMP_DOT_BODY. Requests whose message ID contains a period (.) are rejected. Reserved names are rejected, as described on StaticTokenAuthConfiguration's TokenHttpHeader.</p>"""
    signed_message_composition: "capo_eventbridgev2.types.webhook_signed_message_composition.WebhookSignedMessageComposition"
    """<p>How the provider assembles the message it signs from the request.</p> <ul> <li> <p>BODY - The request body alone. BODY provides no replay protection.</p> </li> <li> <p>TIMESTAMP_DOT_BODY - &lt;timestamp&gt;.&lt;body&gt;. Requires TimestampHttpHeader.</p> </li> <li> <p>MESSAGE_ID_DOT_TIMESTAMP_DOT_BODY - &lt;messageId&gt;.&lt;timestamp&gt;.&lt;body&gt;, as in the Standard Webhooks specification. Requires TimestampHttpHeader and MessageIdHttpHeader.</p> </li> </ul>"""
    secret_value: NotRequired[
        "capo_eventbridgev2.types.webhook_secret_value.WebhookSecretValue"
    ]
    """<p>The signing key shared with the provider. If you omit it, EventBridge generates one. EventBridge stores the key only in AWS Secrets Manager and never returns it, including from DescribeEventSource. The key must be 16 to 512 bytes; with BASE64 SecretEncoding, this is measured after decoding.</p>"""
    secret_encoding: NotRequired[
        "capo_eventbridgev2.types.webhook_secret_encoding.WebhookSecretEncoding"
    ]
    """<p>How the secret is encoded. RAW uses the secret's characters as the signing key. BASE64 decodes the secret first, as providers that follow the Standard Webhooks specification require. The default is RAW.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: WebhookHmacAuthConfiguration) -> dict:
    out: dict = {}
    import capo_eventbridgev2.types.webhook_hmac_algorithm

    out["Algorithm"] = capo_eventbridgev2.types.webhook_hmac_algorithm._serialize_cbor(
        value["algorithm"]
    )
    import capo_eventbridgev2.types.webhook_hmac_encoding

    out["Encoding"] = capo_eventbridgev2.types.webhook_hmac_encoding._serialize_cbor(
        value["encoding"]
    )
    out["SignatureHttpHeader"] = value["signature_http_header"]
    if "signature_prefix" in value:
        out["SignaturePrefix"] = value["signature_prefix"]
    if "delimiter" in value:
        out["Delimiter"] = value["delimiter"]
    if "timestamp_http_header" in value:
        out["TimestampHttpHeader"] = value["timestamp_http_header"]
    if "timestamp_prefix" in value:
        out["TimestampPrefix"] = value["timestamp_prefix"]
    if "timestamp_tolerance_in_seconds" in value:
        out["TimestampToleranceInSeconds"] = value["timestamp_tolerance_in_seconds"]
    if "message_id_http_header" in value:
        out["MessageIdHttpHeader"] = value["message_id_http_header"]
    import capo_eventbridgev2.types.webhook_signed_message_composition

    out["SignedMessageComposition"] = (
        capo_eventbridgev2.types.webhook_signed_message_composition._serialize_cbor(
            value["signed_message_composition"]
        )
    )
    if "secret_value" in value:
        out["SecretValue"] = value["secret_value"]
    if "secret_encoding" in value:
        import capo_eventbridgev2.types.webhook_secret_encoding

        out["SecretEncoding"] = (
            capo_eventbridgev2.types.webhook_secret_encoding._serialize_cbor(
                value["secret_encoding"]
            )
        )
    return out


def _deserialize_cbor(data: dict) -> WebhookHmacAuthConfiguration:
    out: WebhookHmacAuthConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Algorithm") is not None:
        import capo_eventbridgev2.types.webhook_hmac_algorithm

        out["algorithm"] = (
            capo_eventbridgev2.types.webhook_hmac_algorithm._deserialize_cbor(
                data["Algorithm"]
            )
        )
    else:
        import typing

        out["algorithm"] = typing.cast(
            "capo_eventbridgev2.types.webhook_hmac_algorithm.WebhookHmacAlgorithm", ""
        )
    if data.get("Encoding") is not None:
        import capo_eventbridgev2.types.webhook_hmac_encoding

        out["encoding"] = (
            capo_eventbridgev2.types.webhook_hmac_encoding._deserialize_cbor(
                data["Encoding"]
            )
        )
    else:
        import typing

        out["encoding"] = typing.cast(
            "capo_eventbridgev2.types.webhook_hmac_encoding.WebhookHmacEncoding", ""
        )
    if data.get("SignatureHttpHeader") is not None:
        out["signature_http_header"] = data["SignatureHttpHeader"]
    else:
        out["signature_http_header"] = ""
    if data.get("SignaturePrefix") is not None:
        out["signature_prefix"] = data["SignaturePrefix"]
    if data.get("Delimiter") is not None:
        out["delimiter"] = data["Delimiter"]
    if data.get("TimestampHttpHeader") is not None:
        out["timestamp_http_header"] = data["TimestampHttpHeader"]
    if data.get("TimestampPrefix") is not None:
        out["timestamp_prefix"] = data["TimestampPrefix"]
    if data.get("TimestampToleranceInSeconds") is not None:
        out["timestamp_tolerance_in_seconds"] = data["TimestampToleranceInSeconds"]
    if data.get("MessageIdHttpHeader") is not None:
        out["message_id_http_header"] = data["MessageIdHttpHeader"]
    if data.get("SignedMessageComposition") is not None:
        import capo_eventbridgev2.types.webhook_signed_message_composition

        out["signed_message_composition"] = (
            capo_eventbridgev2.types.webhook_signed_message_composition._deserialize_cbor(
                data["SignedMessageComposition"]
            )
        )
    else:
        import typing

        out["signed_message_composition"] = typing.cast(
            "capo_eventbridgev2.types.webhook_signed_message_composition.WebhookSignedMessageComposition",
            "",
        )
    if data.get("SecretValue") is not None:
        out["secret_value"] = data["SecretValue"]
    if data.get("SecretEncoding") is not None:
        import capo_eventbridgev2.types.webhook_secret_encoding

        out["secret_encoding"] = (
            capo_eventbridgev2.types.webhook_secret_encoding._deserialize_cbor(
                data["SecretEncoding"]
            )
        )
    return out


def _redact_sensitive(value: WebhookHmacAuthConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "secret_value" in value:
        out["secret_value"] = "*** Sensitive Data Redacted ***"
    return out
