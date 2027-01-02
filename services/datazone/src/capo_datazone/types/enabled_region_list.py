"""Generated from Smithy shape ``com.amazonaws.datazone#EnabledRegionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.region_name

EnabledRegionList: TypeAlias = list["capo_datazone.types.region_name.RegionName"]


# --- restJson1 ser/de ---
def _serialize_json(value: EnabledRegionList) -> list:
    return list(value)


def _deserialize_json(data: list) -> EnabledRegionList:
    return [item for item in data if item is not None]
