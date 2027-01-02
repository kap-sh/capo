"""Generated from Smithy shape ``com.amazonaws.context#EntityType``."""

from typing import Literal, TypeAlias, cast

EntityType: TypeAlias = Literal[
    "NODE",
    "EDGE",
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> EntityType:
    return cast(EntityType, data)
