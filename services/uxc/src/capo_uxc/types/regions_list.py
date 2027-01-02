"""Generated from Smithy shape ``com.amazonaws.uxc#RegionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_uxc.types.region

RegionsList: TypeAlias = list["capo_uxc.types.region.Region"]


# --- restJson1 ser/de ---
def _serialize_json(value: RegionsList) -> list:
    return list(value)


def _deserialize_json(data: list) -> RegionsList:
    return [item for item in data if item is not None]
