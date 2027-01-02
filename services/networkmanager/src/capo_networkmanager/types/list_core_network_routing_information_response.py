"""Generated from Smithy shape ``com.amazonaws.networkmanager#ListCoreNetworkRoutingInformationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.core_network_routing_information_list
    import capo_networkmanager.types.next_token


class ListCoreNetworkRoutingInformationResponse(TypedDict, closed=True):
    core_network_routing_information: NotRequired[
        "capo_networkmanager.types.core_network_routing_information_list.CoreNetworkRoutingInformationList"
    ]
    """<p>The list of routing information for the core network.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCoreNetworkRoutingInformationResponse:
    out: ListCoreNetworkRoutingInformationResponse = {}  # type: ignore[typeddict-item]
    if data.get("CoreNetworkRoutingInformation") is not None:
        import capo_networkmanager.types.core_network_routing_information_list

        out["core_network_routing_information"] = (
            capo_networkmanager.types.core_network_routing_information_list._deserialize_json(
                data["CoreNetworkRoutingInformation"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
