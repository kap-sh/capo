"""Generated from Smithy shape ``com.amazonaws.quicksight#FunnelChartDimensionFieldList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.dimension_field

FunnelChartDimensionFieldList: TypeAlias = list[
    "capo_quicksight.types.dimension_field.DimensionField"
]


# --- restJson1 ser/de ---
def _serialize_json(value: FunnelChartDimensionFieldList) -> list:
    import capo_quicksight.types.dimension_field

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.dimension_field._serialize_json(item))
    return out


def _deserialize_json(data: list) -> FunnelChartDimensionFieldList:
    import capo_quicksight.types.dimension_field

    out: FunnelChartDimensionFieldList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.dimension_field._deserialize_json(item))
    return out


def _redact_sensitive(value: FunnelChartDimensionFieldList) -> list[Any]:
    import capo_quicksight.types.dimension_field

    return [
        capo_quicksight.types.dimension_field._redact_sensitive(item) for item in value
    ]
