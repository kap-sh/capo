"""Generated from Smithy shape ``com.amazonaws.medialive#ListNodesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_describe_node_summary
    import capo_medialive.types.__string


class ListNodesResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_medialive.types.__string.__string"]
    """Token for the next result."""
    nodes: NotRequired[
        "capo_medialive.types.__list_of_describe_node_summary.__listOfDescribeNodeSummary"
    ]
    """An array of Nodes that exist in the Cluster."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListNodesResponse:
    out: ListNodesResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("nodes") is not None:
        import capo_medialive.types.__list_of_describe_node_summary

        out["nodes"] = (
            capo_medialive.types.__list_of_describe_node_summary._deserialize_json(
                data["nodes"]
            )
        )
    return out
