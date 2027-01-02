"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#ListEventSourcesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.event_source_name_prefix
    import capo_cloudwatch_events.types.limit_max100
    import capo_cloudwatch_events.types.next_token


class ListEventSourcesRequest(TypedDict, closed=True):
    name_prefix: NotRequired[
        "capo_cloudwatch_events.types.event_source_name_prefix.EventSourceNamePrefix"
    ]
    """<p>Specifying this limits the results to only those partner event sources with names that start with the specified prefix.</p>"""
    next_token: NotRequired["capo_cloudwatch_events.types.next_token.NextToken"]
    """<p>The token returned by a previous call to retrieve the next set of results.</p>"""
    limit: NotRequired["capo_cloudwatch_events.types.limit_max100.LimitMax100"]
    """<p>Specifying this limits the number of results returned by this operation. The operation also returns a NextToken which you can use in a subsequent operation to retrieve the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListEventSourcesRequest) -> dict:
    out: dict = {}
    if "name_prefix" in value:
        out["NamePrefix"] = value["name_prefix"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "limit" in value:
        out["Limit"] = value["limit"]
    return out
