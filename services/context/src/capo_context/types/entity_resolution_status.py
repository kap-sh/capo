"""Generated from Smithy shape ``com.amazonaws.context#EntityResolutionStatus``."""

from typing import Literal, TypeAlias, cast

EntityResolutionStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: EntityResolutionStatus) -> str:
    return value


def deserialize_cbor(data: str) -> EntityResolutionStatus:
    return cast(EntityResolutionStatus, data)
