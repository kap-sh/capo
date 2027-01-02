"""Generated from Smithy shape ``com.amazonaws.networkmanager#GetCoreNetworkChangeEventsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.core_network_change_event_list
    import capo_networkmanager.types.next_token


class GetCoreNetworkChangeEventsResponse(TypedDict, closed=True):
    core_network_change_events: NotRequired[
        "capo_networkmanager.types.core_network_change_event_list.CoreNetworkChangeEventList"
    ]
    """<p>The response to <code>GetCoreNetworkChangeEventsRequest</code>.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCoreNetworkChangeEventsResponse:
    out: GetCoreNetworkChangeEventsResponse = {}  # type: ignore[typeddict-item]
    if data.get("CoreNetworkChangeEvents") is not None:
        import capo_networkmanager.types.core_network_change_event_list

        out["core_network_change_events"] = (
            capo_networkmanager.types.core_network_change_event_list._deserialize_json(
                data["CoreNetworkChangeEvents"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
