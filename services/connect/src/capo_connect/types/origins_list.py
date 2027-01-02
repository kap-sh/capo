"""Generated from Smithy shape ``com.amazonaws.connect#OriginsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.origin

OriginsList: TypeAlias = list["capo_connect.types.origin.Origin"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> OriginsList:
    return [item for item in data if item is not None]
