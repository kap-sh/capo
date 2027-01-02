"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#ListSignalCatalogNodesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotfleetwise.types.next_token
    import capo_iotfleetwise.types.nodes


class ListSignalCatalogNodesResponse(TypedDict, closed=True):
    nodes: NotRequired["capo_iotfleetwise.types.nodes.Nodes"]
    """<p> A list of information about nodes. </p>"""
    next_token: NotRequired["capo_iotfleetwise.types.next_token.nextToken"]
    """<p> The token to retrieve the next set of results, or <code>null</code> if there are no more results. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListSignalCatalogNodesResponse:
    out: ListSignalCatalogNodesResponse = {}  # type: ignore[typeddict-item]
    if data.get("nodes") is not None:
        import capo_iotfleetwise.types.nodes

        out["nodes"] = capo_iotfleetwise.types.nodes._deserialize_aws_json_1_0(
            data["nodes"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
