"""Generated from Smithy shape ``com.amazonaws.quicksight#GeospatialLayerDimensionFieldList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.dimension_field

GeospatialLayerDimensionFieldList: TypeAlias = list[
    "capo_quicksight.types.dimension_field.DimensionField"
]


# --- restJson1 ser/de ---
def _serialize_json(value: GeospatialLayerDimensionFieldList) -> list:
    import capo_quicksight.types.dimension_field

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.dimension_field._serialize_json(item))
    return out


def _deserialize_json(data: list) -> GeospatialLayerDimensionFieldList:
    import capo_quicksight.types.dimension_field

    out: GeospatialLayerDimensionFieldList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.dimension_field._deserialize_json(item))
    return out


def _redact_sensitive(value: GeospatialLayerDimensionFieldList) -> list[Any]:
    import capo_quicksight.types.dimension_field

    return [
        capo_quicksight.types.dimension_field._redact_sensitive(item) for item in value
    ]
