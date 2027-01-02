"""Generated from Smithy shape ``com.amazonaws.resourceexplorer2#CFNResourceTypeList``."""

from typing import TypeAlias

CFNResourceTypeList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CFNResourceTypeList:
    return [item for item in data if item is not None]
