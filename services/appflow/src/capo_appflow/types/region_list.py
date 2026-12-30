"""Generated from Smithy shape ``com.amazonaws.appflow#RegionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.region

RegionList: TypeAlias = list["capo_appflow.types.region.Region"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> RegionList:
    return [item for item in data if item is not None]
