"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#WebhookHmacEncoding``."""

from typing import Literal, TypeAlias, cast

"""<p>Encodings supported for HMAC signatures.</p>"""
WebhookHmacEncoding: TypeAlias = Literal[
    "HEX",
    "BASE64",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: WebhookHmacEncoding) -> str:
    return value


def _deserialize_cbor(data: str) -> WebhookHmacEncoding:
    return cast(WebhookHmacEncoding, data)
