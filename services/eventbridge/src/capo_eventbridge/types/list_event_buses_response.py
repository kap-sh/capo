"""Generated from Smithy shape ``com.amazonaws.eventbridge#ListEventBusesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridge.types.event_bus_list
    import capo_eventbridge.types.next_token


class ListEventBusesResponse(TypedDict, closed=True):
    event_buses: NotRequired["capo_eventbridge.types.event_bus_list.EventBusList"]
    """<p>This list of event buses.</p>"""
    next_token: NotRequired["capo_eventbridge.types.next_token.NextToken"]
    """<p>A token indicating there are more results available. If there are no more results, no token is included in the response.</p> <p>The value of <code>nextToken</code> is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.</p> <p> Using an expired pagination token results in an <code>HTTP 400 InvalidToken</code> error.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListEventBusesResponse:
    out: ListEventBusesResponse = {}  # type: ignore[typeddict-item]
    if data.get("EventBuses") is not None:
        import capo_eventbridge.types.event_bus_list

        out["event_buses"] = (
            capo_eventbridge.types.event_bus_list._deserialize_aws_json_1_1(
                data["EventBuses"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
