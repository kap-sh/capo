"""Generated from Smithy shape ``com.amazonaws.resourceexplorer2#RegionList``."""

from typing import TypeAlias

RegionList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: RegionList) -> list:
    return list(value)


def _deserialize_json(data: list) -> RegionList:
    return [item for item in data if item is not None]
