"""Generated from Smithy shape ``com.amazonaws.sagemakertrainingsessionruntime#DoubleList``."""

from typing import TypeAlias

DoubleList: TypeAlias = list["float"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DoubleList:
    return [float(item) for item in data if item is not None]
