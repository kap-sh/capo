"""Generated from Smithy shape ``com.amazonaws.networkmanager#GetNetworkResourceCountsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.network_resource_count_list
    import capo_networkmanager.types.next_token


class GetNetworkResourceCountsResponse(TypedDict, closed=True):
    network_resource_counts: NotRequired[
        "capo_networkmanager.types.network_resource_count_list.NetworkResourceCountList"
    ]
    """<p>The count of resources.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetNetworkResourceCountsResponse:
    out: GetNetworkResourceCountsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NetworkResourceCounts") is not None:
        import capo_networkmanager.types.network_resource_count_list

        out["network_resource_counts"] = (
            capo_networkmanager.types.network_resource_count_list._deserialize_json(
                data["NetworkResourceCounts"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
