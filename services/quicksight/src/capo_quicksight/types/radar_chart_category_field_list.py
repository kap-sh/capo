"""Generated from Smithy shape ``com.amazonaws.quicksight#RadarChartCategoryFieldList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.dimension_field

RadarChartCategoryFieldList: TypeAlias = list[
    "capo_quicksight.types.dimension_field.DimensionField"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RadarChartCategoryFieldList) -> list:
    import capo_quicksight.types.dimension_field

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.dimension_field._serialize_json(item))
    return out


def _deserialize_json(data: list) -> RadarChartCategoryFieldList:
    import capo_quicksight.types.dimension_field

    out: RadarChartCategoryFieldList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.dimension_field._deserialize_json(item))
    return out


def _redact_sensitive(value: RadarChartCategoryFieldList) -> list[Any]:
    import capo_quicksight.types.dimension_field

    return [
        capo_quicksight.types.dimension_field._redact_sensitive(item) for item in value
    ]
