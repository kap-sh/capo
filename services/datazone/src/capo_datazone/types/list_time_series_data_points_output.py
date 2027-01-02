"""Generated from Smithy shape ``com.amazonaws.datazone#ListTimeSeriesDataPointsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.pagination_token
    import capo_datazone.types.time_series_data_point_summary_form_output_list


class ListTimeSeriesDataPointsOutput(TypedDict, closed=True):
    items: NotRequired[
        "capo_datazone.types.time_series_data_point_summary_form_output_list.TimeSeriesDataPointSummaryFormOutputList"
    ]
    """<p>The results of the ListTimeSeriesDataPoints action. </p>"""
    next_token: NotRequired["capo_datazone.types.pagination_token.PaginationToken"]
    """<p>When the number of data points is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of data points, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListTimeSeriesDataPoints to list the next set of data points.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTimeSeriesDataPointsOutput:
    out: ListTimeSeriesDataPointsOutput = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_datazone.types.time_series_data_point_summary_form_output_list

        out["items"] = (
            capo_datazone.types.time_series_data_point_summary_form_output_list._deserialize_json(
                data["items"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
