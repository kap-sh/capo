"""Generated from Smithy shape ``com.amazonaws.location#CustomLayerList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_location.types.custom_layer

CustomLayerList: TypeAlias = list["capo_location.types.custom_layer.CustomLayer"]


# --- restJson1 ser/de ---
def _serialize_json(value: CustomLayerList) -> list:
    return list(value)


def _deserialize_json(data: list) -> CustomLayerList:
    return [item for item in data if item is not None]
