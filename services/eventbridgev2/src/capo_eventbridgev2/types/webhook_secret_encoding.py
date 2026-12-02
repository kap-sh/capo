"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#WebhookSecretEncoding``."""

from typing import Literal, TypeAlias, cast

"""<p>Encodings supported for an HMAC secret.</p>"""
WebhookSecretEncoding: TypeAlias = Literal[
    "RAW",
    "BASE64",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: WebhookSecretEncoding) -> str:
    return value


def deserialize_cbor(data: str) -> WebhookSecretEncoding:
    return cast(WebhookSecretEncoding, data)
