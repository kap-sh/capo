"""Generated from Smithy shape ``com.amazonaws.context#NeighborNode``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.generic_node_id
    import capo_context.types.metadata
    import capo_context.types.path_edges_list


class NeighborNode(TypedDict, closed=True):
    node_id: "capo_context.types.generic_node_id.GenericNodeId"
    """<p>Unique identifier of the neighbor node.</p>"""
    properties: NotRequired["capo_context.types.metadata.Metadata"]
    """<p>Arbitrary key-value properties stored on this neighbor node.</p>"""
    depth: "int"
    """<p>The depth at which the traversal found this neighbor (1 = directly connected to seed, 2 = two edges away, and so on).</p>"""
    path_edges: NotRequired["capo_context.types.path_edges_list.PathEdgesList"]
    """<p>The edges along the path from the seed node to this neighbor, preserving traversal order.</p>"""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> NeighborNode:
    out: NeighborNode = {}  # type: ignore[typeddict-item]
    if data.get("nodeId") is not None:
        out["node_id"] = data["nodeId"]
    else:
        out["node_id"] = ""
    if data.get("properties") is not None:
        import capo_context.types.metadata

        out["properties"] = capo_context.types.metadata._deserialize_cbor(
            data["properties"]
        )
    if data.get("depth") is not None:
        out["depth"] = data["depth"]
    else:
        out["depth"] = 0
    if data.get("pathEdges") is not None:
        import capo_context.types.path_edges_list

        out["path_edges"] = capo_context.types.path_edges_list._deserialize_cbor(
            data["pathEdges"]
        )
    return out


def _redact_sensitive(value: NeighborNode) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "properties" in value:
        import capo_context.types.metadata

        out["properties"] = capo_context.types.metadata._redact_sensitive(
            value["properties"]
        )
    if "path_edges" in value:
        import capo_context.types.path_edges_list

        out["path_edges"] = capo_context.types.path_edges_list._redact_sensitive(
            value["path_edges"]
        )
    return out
