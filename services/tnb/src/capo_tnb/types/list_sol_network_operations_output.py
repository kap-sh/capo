"""Generated from Smithy shape ``com.amazonaws.tnb#ListSolNetworkOperationsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_tnb.types.list_sol_network_operations_resources
    import capo_tnb.types.pagination_token


class ListSolNetworkOperationsOutput(TypedDict, closed=True):
    next_token: NotRequired["capo_tnb.types.pagination_token.PaginationToken"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""
    network_operations: NotRequired[
        "capo_tnb.types.list_sol_network_operations_resources.ListSolNetworkOperationsResources"
    ]
    """<p>Lists network operation occurrences. Lifecycle management operations are deploy, update, or delete operations.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSolNetworkOperationsOutput:
    out: ListSolNetworkOperationsOutput = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("networkOperations") is not None:
        import capo_tnb.types.list_sol_network_operations_resources

        out["network_operations"] = (
            capo_tnb.types.list_sol_network_operations_resources._deserialize_json(
                data["networkOperations"]
            )
        )
    return out
