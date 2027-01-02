"""Generated from Smithy shape ``com.amazonaws.resourceexplorer2#ManagedViewArnList``."""

from typing import TypeAlias

ManagedViewArnList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ManagedViewArnList:
    return [item for item in data if item is not None]
