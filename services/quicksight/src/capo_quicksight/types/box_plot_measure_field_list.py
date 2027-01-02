"""Generated from Smithy shape ``com.amazonaws.quicksight#BoxPlotMeasureFieldList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.measure_field

BoxPlotMeasureFieldList: TypeAlias = list[
    "capo_quicksight.types.measure_field.MeasureField"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BoxPlotMeasureFieldList) -> list:
    import capo_quicksight.types.measure_field

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.measure_field._serialize_json(item))
    return out


def _deserialize_json(data: list) -> BoxPlotMeasureFieldList:
    import capo_quicksight.types.measure_field

    out: BoxPlotMeasureFieldList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.measure_field._deserialize_json(item))
    return out


def _redact_sensitive(value: BoxPlotMeasureFieldList) -> list[Any]:
    import capo_quicksight.types.measure_field

    return [
        capo_quicksight.types.measure_field._redact_sensitive(item) for item in value
    ]
