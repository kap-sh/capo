"""Generated from Smithy shape ``com.amazonaws.datazone#TimeSeriesDataPointSummaryFormOutputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.time_series_data_point_summary_form_output

TimeSeriesDataPointSummaryFormOutputList: TypeAlias = list[
    "capo_datazone.types.time_series_data_point_summary_form_output.TimeSeriesDataPointSummaryFormOutput"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TimeSeriesDataPointSummaryFormOutputList:
    import capo_datazone.types.time_series_data_point_summary_form_output

    out: TimeSeriesDataPointSummaryFormOutputList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_datazone.types.time_series_data_point_summary_form_output._deserialize_json(
                item
            )
        )
    return out
