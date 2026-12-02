"""Generated from Smithy shape ``com.amazonaws.amplifygen3#RegionLimitList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.region_limit

RegionLimitList: TypeAlias = list["capo_amplifygen3.types.region_limit.RegionLimit"]


# --- restJson1 ser/de ---
def serialize_json(value: RegionLimitList) -> list:
    import capo_amplifygen3.types.region_limit

    out: list = []
    for item in value:
        out.append(capo_amplifygen3.types.region_limit.serialize_json(item))
    return out


def deserialize_json(data: list) -> RegionLimitList:
    import capo_amplifygen3.types.region_limit

    out: RegionLimitList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifygen3.types.region_limit.deserialize_json(item))
    return out
