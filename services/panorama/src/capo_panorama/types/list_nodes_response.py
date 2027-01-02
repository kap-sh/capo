"""Generated from Smithy shape ``com.amazonaws.panorama#ListNodesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.nodes_list
    import capo_panorama.types.token


class ListNodesResponse(TypedDict, closed=True):
    nodes: NotRequired["capo_panorama.types.nodes_list.NodesList"]
    """<p>A list of nodes.</p>"""
    next_token: NotRequired["capo_panorama.types.token.Token"]
    """<p>A pagination token that's included if more results are available.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListNodesResponse:
    out: ListNodesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Nodes") is not None:
        import capo_panorama.types.nodes_list

        out["nodes"] = capo_panorama.types.nodes_list._deserialize_json(data["Nodes"])
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
