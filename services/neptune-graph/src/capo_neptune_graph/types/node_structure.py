"""Generated from Smithy shape ``com.amazonaws.neptunegraph#NodeStructure``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptune_graph.types.node_properties
    import capo_neptune_graph.types.outgoing_edge_labels


class NodeStructure(TypedDict, closed=True):
    count: NotRequired["int"]
    """<p>The number of instances of this node.</p>"""
    node_properties: NotRequired[
        "capo_neptune_graph.types.node_properties.NodeProperties"
    ]
    """<p>Properties associated with this node.</p>"""
    distinct_outgoing_edge_labels: NotRequired[
        "capo_neptune_graph.types.outgoing_edge_labels.OutgoingEdgeLabels"
    ]
    """<p>The outgoing edge labels associated with this node.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NodeStructure:
    out: NodeStructure = {}  # type: ignore[typeddict-item]
    if data.get("count") is not None:
        out["count"] = data["count"]
    if data.get("nodeProperties") is not None:
        import capo_neptune_graph.types.node_properties

        out["node_properties"] = (
            capo_neptune_graph.types.node_properties._deserialize_json(
                data["nodeProperties"]
            )
        )
    if data.get("distinctOutgoingEdgeLabels") is not None:
        import capo_neptune_graph.types.outgoing_edge_labels

        out["distinct_outgoing_edge_labels"] = (
            capo_neptune_graph.types.outgoing_edge_labels._deserialize_json(
                data["distinctOutgoingEdgeLabels"]
            )
        )
    return out
