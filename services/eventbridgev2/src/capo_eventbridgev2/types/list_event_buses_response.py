"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#ListEventBusesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridgev2.types.event_bus_summary_list
    import capo_eventbridgev2.types.next_token


class ListEventBusesResponse(TypedDict, closed=True):
    event_buses: NotRequired[
        "capo_eventbridgev2.types.event_bus_summary_list.EventBusSummaryList"
    ]
    """<p>List of event bus summaries.</p>"""
    next_token: NotRequired["capo_eventbridgev2.types.next_token.NextToken"]
    """<p>Opaque pagination token returned by a List operation. Pass it back in the next request to retrieve the next page of results.</p>"""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListEventBusesResponse:
    out: ListEventBusesResponse = {}  # type: ignore[typeddict-item]
    if data.get("EventBuses") is not None:
        import capo_eventbridgev2.types.event_bus_summary_list

        out["event_buses"] = (
            capo_eventbridgev2.types.event_bus_summary_list._deserialize_cbor(
                data["EventBuses"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
