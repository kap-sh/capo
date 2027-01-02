"""Generated from Smithy shape ``com.amazonaws.networkmanager#ListCoreNetworksResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.core_network_summary_list
    import capo_networkmanager.types.next_token


class ListCoreNetworksResponse(TypedDict, closed=True):
    core_networks: NotRequired[
        "capo_networkmanager.types.core_network_summary_list.CoreNetworkSummaryList"
    ]
    """<p>Describes the list of core networks.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCoreNetworksResponse:
    out: ListCoreNetworksResponse = {}  # type: ignore[typeddict-item]
    if data.get("CoreNetworks") is not None:
        import capo_networkmanager.types.core_network_summary_list

        out["core_networks"] = (
            capo_networkmanager.types.core_network_summary_list._deserialize_json(
                data["CoreNetworks"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
