"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ResourceTypeList``."""

from typing import TypeAlias

ResourceTypeList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResourceTypeList:
    return [item for item in data if item is not None]
