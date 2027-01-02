"""Generated from Smithy shape ``com.amazonaws.managedblockchain#ListNodesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.node_summary_list
    import capo_managedblockchain.types.pagination_token


class ListNodesOutput(TypedDict, closed=True):
    nodes: NotRequired["capo_managedblockchain.types.node_summary_list.NodeSummaryList"]
    """<p>An array of <code>NodeSummary</code> objects that contain configuration properties for each node.</p>"""
    next_token: NotRequired[
        "capo_managedblockchain.types.pagination_token.PaginationToken"
    ]
    """<p>The pagination token that indicates the next set of results to retrieve.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListNodesOutput:
    out: ListNodesOutput = {}  # type: ignore[typeddict-item]
    if data.get("Nodes") is not None:
        import capo_managedblockchain.types.node_summary_list

        out["nodes"] = capo_managedblockchain.types.node_summary_list._deserialize_json(
            data["Nodes"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
