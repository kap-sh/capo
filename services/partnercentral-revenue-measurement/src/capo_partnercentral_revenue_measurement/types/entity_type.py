"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#EntityType``."""

from typing import Literal, TypeAlias, cast

EntityType: TypeAlias = Literal[
    "OFFER",
    "OPPORTUNITY",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: EntityType) -> str:
    return value


def _deserialize_cbor(data: str) -> EntityType:
    return cast(EntityType, data)
