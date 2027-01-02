"""Generated from Smithy shape ``com.amazonaws.iot#DimensionNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.dimension_name

DimensionNames: TypeAlias = list["capo_iot.types.dimension_name.DimensionName"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DimensionNames:
    return [item for item in data if item is not None]
