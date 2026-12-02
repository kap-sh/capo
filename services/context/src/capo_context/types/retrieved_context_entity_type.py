"""Generated from Smithy shape ``com.amazonaws.context#RetrievedContextEntityType``."""

from typing import Literal, TypeAlias, cast

RetrievedContextEntityType: TypeAlias = Literal[
    "NODE",
    "EDGE",
    "DOCUMENT",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: RetrievedContextEntityType) -> str:
    return value


def deserialize_cbor(data: str) -> RetrievedContextEntityType:
    return cast(RetrievedContextEntityType, data)
