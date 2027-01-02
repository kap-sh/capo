"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#ManagedThingAssociationStatus``."""

from typing import Literal, TypeAlias, cast

ManagedThingAssociationStatus: TypeAlias = Literal[
    "PRE_ASSOCIATED",
    "ASSOCIATED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ManagedThingAssociationStatus:
    return cast(ManagedThingAssociationStatus, data)
