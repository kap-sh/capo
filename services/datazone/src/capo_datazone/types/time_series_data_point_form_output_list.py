"""Generated from Smithy shape ``com.amazonaws.datazone#TimeSeriesDataPointFormOutputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.time_series_data_point_form_output

TimeSeriesDataPointFormOutputList: TypeAlias = list[
    "capo_datazone.types.time_series_data_point_form_output.TimeSeriesDataPointFormOutput"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TimeSeriesDataPointFormOutputList:
    import capo_datazone.types.time_series_data_point_form_output

    out: TimeSeriesDataPointFormOutputList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_datazone.types.time_series_data_point_form_output._deserialize_json(
                item
            )
        )
    return out
