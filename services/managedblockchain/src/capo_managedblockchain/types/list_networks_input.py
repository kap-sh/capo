"""Generated from Smithy shape ``com.amazonaws.managedblockchain#ListNetworksInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.framework
    import capo_managedblockchain.types.network_list_max_results
    import capo_managedblockchain.types.network_status
    import capo_managedblockchain.types.pagination_token
    import capo_managedblockchain.types.string


class ListNetworksInput(TypedDict, closed=True):
    name: NotRequired["capo_managedblockchain.types.string.String"]
    """<p>The name of the network.</p>"""
    framework: NotRequired["capo_managedblockchain.types.framework.Framework"]
    """<p>An optional framework specifier. If provided, only networks of this framework type are listed.</p>"""
    status: NotRequired["capo_managedblockchain.types.network_status.NetworkStatus"]
    """<p>An optional status specifier. If provided, only networks currently in this status are listed.</p> <p>Applies only to Hyperledger Fabric.</p>"""
    max_results: NotRequired[
        "capo_managedblockchain.types.network_list_max_results.NetworkListMaxResults"
    ]
    """<p>The maximum number of networks to list.</p>"""
    next_token: NotRequired[
        "capo_managedblockchain.types.pagination_token.PaginationToken"
    ]
    """<p>The pagination token that indicates the next set of results to retrieve.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListNetworksInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListNetworksInput:
    out: ListNetworksInput = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Framework") is not None:
        import capo_managedblockchain.types.framework

        out["framework"] = capo_managedblockchain.types.framework.deserialize_json(
            data["Framework"]
        )
    if data.get("Status") is not None:
        import capo_managedblockchain.types.network_status

        out["status"] = capo_managedblockchain.types.network_status.deserialize_json(
            data["Status"]
        )
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
