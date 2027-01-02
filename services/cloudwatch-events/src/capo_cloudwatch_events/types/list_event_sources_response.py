"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#ListEventSourcesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.event_source_list
    import capo_cloudwatch_events.types.next_token


class ListEventSourcesResponse(TypedDict, closed=True):
    event_sources: NotRequired[
        "capo_cloudwatch_events.types.event_source_list.EventSourceList"
    ]
    """<p>The list of event sources.</p>"""
    next_token: NotRequired["capo_cloudwatch_events.types.next_token.NextToken"]
    """<p>A token you can use in a subsequent operation to retrieve the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListEventSourcesResponse:
    out: ListEventSourcesResponse = {}  # type: ignore[typeddict-item]
    if data.get("EventSources") is not None:
        import capo_cloudwatch_events.types.event_source_list

        out["event_sources"] = (
            capo_cloudwatch_events.types.event_source_list._deserialize_aws_json_1_1(
                data["EventSources"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
