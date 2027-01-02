"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#ListCustomRoutingListenersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_global_accelerator.types.custom_routing_listeners
    import capo_global_accelerator.types.generic_string


class ListCustomRoutingListenersResponse(TypedDict, closed=True):
    listeners: NotRequired[
        "capo_global_accelerator.types.custom_routing_listeners.CustomRoutingListeners"
    ]
    """<p>The list of listeners for a custom routing accelerator.</p>"""
    next_token: NotRequired[
        "capo_global_accelerator.types.generic_string.GenericString"
    ]
    """<p>The token for the next set of results. You receive this token from a previous call.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListCustomRoutingListenersResponse:
    out: ListCustomRoutingListenersResponse = {}  # type: ignore[typeddict-item]
    if data.get("Listeners") is not None:
        import capo_global_accelerator.types.custom_routing_listeners

        out["listeners"] = (
            capo_global_accelerator.types.custom_routing_listeners._deserialize_aws_json_1_1(
                data["Listeners"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
