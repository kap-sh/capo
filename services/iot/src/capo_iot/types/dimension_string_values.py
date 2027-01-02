"""Generated from Smithy shape ``com.amazonaws.iot#DimensionStringValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.dimension_string_value

DimensionStringValues: TypeAlias = list[
    "capo_iot.types.dimension_string_value.DimensionStringValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DimensionStringValues) -> list:
    return list(value)


def _deserialize_json(data: list) -> DimensionStringValues:
    return [item for item in data if item is not None]
