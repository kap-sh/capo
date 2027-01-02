"""Generated from Smithy shape ``com.amazonaws.networkmanager#ListCoreNetworkDryRunRoutesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.network_route_list
    import capo_networkmanager.types.next_token


class ListCoreNetworkDryRunRoutesResponse(TypedDict, closed=True):
    network_routes: NotRequired[
        "capo_networkmanager.types.network_route_list.NetworkRouteList"
    ]
    """<p>The routes that the policy version produces.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCoreNetworkDryRunRoutesResponse:
    out: ListCoreNetworkDryRunRoutesResponse = {}  # type: ignore[typeddict-item]
    if data.get("NetworkRoutes") is not None:
        import capo_networkmanager.types.network_route_list

        out["network_routes"] = (
            capo_networkmanager.types.network_route_list._deserialize_json(
                data["NetworkRoutes"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
