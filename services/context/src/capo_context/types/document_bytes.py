"""Generated from Smithy shape ``com.amazonaws.context#DocumentBytes``."""

from typing import TypeAlias

DocumentBytes: TypeAlias = bytes


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DocumentBytes) -> DocumentBytes:
    return value


def deserialize_cbor(data: DocumentBytes) -> DocumentBytes:
    return data
