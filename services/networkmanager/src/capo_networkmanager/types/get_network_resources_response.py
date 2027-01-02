"""Generated from Smithy shape ``com.amazonaws.networkmanager#GetNetworkResourcesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.network_resource_list
    import capo_networkmanager.types.next_token


class GetNetworkResourcesResponse(TypedDict, closed=True):
    network_resources: NotRequired[
        "capo_networkmanager.types.network_resource_list.NetworkResourceList"
    ]
    """<p>The network resources.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetNetworkResourcesResponse:
    out: GetNetworkResourcesResponse = {}  # type: ignore[typeddict-item]
    if data.get("NetworkResources") is not None:
        import capo_networkmanager.types.network_resource_list

        out["network_resources"] = (
            capo_networkmanager.types.network_resource_list._deserialize_json(
                data["NetworkResources"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
