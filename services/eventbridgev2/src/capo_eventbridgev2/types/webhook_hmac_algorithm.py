"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#WebhookHmacAlgorithm``."""

from typing import Literal, TypeAlias, cast

"""<p>Hash algorithms supported for hash-based message authentication code (HMAC) signatures.</p>"""
WebhookHmacAlgorithm: TypeAlias = Literal[
    "SHA256",
    "SHA1",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: WebhookHmacAlgorithm) -> str:
    return value


def _deserialize_cbor(data: str) -> WebhookHmacAlgorithm:
    return cast(WebhookHmacAlgorithm, data)
