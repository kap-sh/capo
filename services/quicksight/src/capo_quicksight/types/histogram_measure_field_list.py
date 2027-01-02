"""Generated from Smithy shape ``com.amazonaws.quicksight#HistogramMeasureFieldList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.measure_field

HistogramMeasureFieldList: TypeAlias = list[
    "capo_quicksight.types.measure_field.MeasureField"
]


# --- restJson1 ser/de ---
def _serialize_json(value: HistogramMeasureFieldList) -> list:
    import capo_quicksight.types.measure_field

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.measure_field._serialize_json(item))
    return out


def _deserialize_json(data: list) -> HistogramMeasureFieldList:
    import capo_quicksight.types.measure_field

    out: HistogramMeasureFieldList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.measure_field._deserialize_json(item))
    return out


def _redact_sensitive(value: HistogramMeasureFieldList) -> list[Any]:
    import capo_quicksight.types.measure_field

    return [
        capo_quicksight.types.measure_field._redact_sensitive(item) for item in value
    ]
