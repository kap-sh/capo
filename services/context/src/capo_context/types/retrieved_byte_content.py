"""Generated from Smithy shape ``com.amazonaws.context#RetrievedByteContent``."""

from typing import TypeAlias

RetrievedByteContent: TypeAlias = bytes


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: RetrievedByteContent) -> RetrievedByteContent:
    return value


def deserialize_cbor(data: RetrievedByteContent) -> RetrievedByteContent:
    return data
