"""Generated from Smithy shape ``com.amazonaws.context#RetrievedContextEntityType``."""

from typing import Literal, TypeAlias, cast

RetrievedContextEntityType: TypeAlias = Literal[
    "NODE",
    "EDGE",
    "DOCUMENT",
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> RetrievedContextEntityType:
    return cast(RetrievedContextEntityType, data)
