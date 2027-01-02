"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#ListEventBusesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.event_bus_list
    import capo_cloudwatch_events.types.next_token


class ListEventBusesResponse(TypedDict, closed=True):
    event_buses: NotRequired["capo_cloudwatch_events.types.event_bus_list.EventBusList"]
    """<p>This list of event buses.</p>"""
    next_token: NotRequired["capo_cloudwatch_events.types.next_token.NextToken"]
    """<p>A token you can use in a subsequent operation to retrieve the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListEventBusesResponse:
    out: ListEventBusesResponse = {}  # type: ignore[typeddict-item]
    if data.get("EventBuses") is not None:
        import capo_cloudwatch_events.types.event_bus_list

        out["event_buses"] = (
            capo_cloudwatch_events.types.event_bus_list._deserialize_aws_json_1_1(
                data["EventBuses"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
