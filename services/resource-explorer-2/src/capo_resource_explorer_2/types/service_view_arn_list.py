"""Generated from Smithy shape ``com.amazonaws.resourceexplorer2#ServiceViewArnList``."""

from typing import TypeAlias

ServiceViewArnList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServiceViewArnList:
    return [item for item in data if item is not None]
