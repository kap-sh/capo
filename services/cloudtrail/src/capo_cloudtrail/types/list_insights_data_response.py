"""Generated from Smithy shape ``com.amazonaws.cloudtrail#ListInsightsDataResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.events_list
    import capo_cloudtrail.types.pagination_token


class ListInsightsDataResponse(TypedDict, closed=True):
    events: NotRequired["capo_cloudtrail.types.events_list.EventsList"]
    """<p>A list of events returned based on the InsightSource, DataType or Dimensions specified. The events list is sorted by time. The most recent event is listed first.</p>"""
    next_token: NotRequired["capo_cloudtrail.types.pagination_token.PaginationToken"]
    """<p>The token to use to get the next page of results after a previous API call. If the token does not appear, there are no more results to return. The token must be passed in with the same parameters as the previous call. For example, if the original call specified a EventName as a dimension with <code>PutObject</code> as a value, the call with NextToken should include those same parameters. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListInsightsDataResponse:
    out: ListInsightsDataResponse = {}  # type: ignore[typeddict-item]
    if data.get("Events") is not None:
        import capo_cloudtrail.types.events_list

        out["events"] = capo_cloudtrail.types.events_list._deserialize_aws_json_1_1(
            data["Events"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
