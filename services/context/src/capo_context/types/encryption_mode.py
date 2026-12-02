"""Generated from Smithy shape ``com.amazonaws.context#EncryptionMode``."""

from typing import Literal, TypeAlias, cast

"""<p>How an agent context's stored data is encrypted.</p>"""
EncryptionMode: TypeAlias = Literal[
    "AWS_OWNED",
    "CUSTOMER_MANAGED",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: EncryptionMode) -> str:
    return value


def deserialize_cbor(data: str) -> EncryptionMode:
    return cast(EncryptionMode, data)
