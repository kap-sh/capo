"""Generated from Smithy shape ``com.amazonaws.macie2#GetUsageStatisticsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__list_of_usage_record
    import capo_macie2.types.__string
    import capo_macie2.types.time_range


class GetUsageStatisticsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The string to use in a subsequent request to get the next page of results in a paginated response. This value is null if there are no additional pages.</p>"""
    records: NotRequired["capo_macie2.types.__list_of_usage_record.__listOfUsageRecord"]
    """<p>An array of objects that contains the results of the query. Each object contains the data for an account that matches the filter criteria specified in the request.</p>"""
    time_range: NotRequired["capo_macie2.types.time_range.TimeRange"]
    """<p>The inclusive time period that the usage data applies to. Possible values are: MONTH_TO_DATE, for the current calendar month to date; and, PAST_30_DAYS, for the preceding 30 days.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetUsageStatisticsResponse:
    out: GetUsageStatisticsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("records") is not None:
        import capo_macie2.types.__list_of_usage_record

        out["records"] = capo_macie2.types.__list_of_usage_record._deserialize_json(
            data["records"]
        )
    if data.get("timeRange") is not None:
        import capo_macie2.types.time_range

        out["time_range"] = capo_macie2.types.time_range._deserialize_json(
            data["timeRange"]
        )
    return out
