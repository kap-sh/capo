"""Generated from Smithy shape ``com.amazonaws.neptunedata#NodeStructure``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptunedata.types.node_properties
    import capo_neptunedata.types.outgoing_edge_labels


class NodeStructure(TypedDict, closed=True):
    count: NotRequired["int"]
    """<p>Number of nodes that have this specific structure.</p>"""
    node_properties: NotRequired[
        "capo_neptunedata.types.node_properties.NodeProperties"
    ]
    """<p>A list of the node properties present in this specific structure.</p>"""
    distinct_outgoing_edge_labels: NotRequired[
        "capo_neptunedata.types.outgoing_edge_labels.OutgoingEdgeLabels"
    ]
    """<p>A list of distinct outgoing edge labels present in this specific structure.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NodeStructure:
    out: NodeStructure = {}  # type: ignore[typeddict-item]
    if data.get("count") is not None:
        out["count"] = data["count"]
    if data.get("nodeProperties") is not None:
        import capo_neptunedata.types.node_properties

        out["node_properties"] = (
            capo_neptunedata.types.node_properties._deserialize_json(
                data["nodeProperties"]
            )
        )
    if data.get("distinctOutgoingEdgeLabels") is not None:
        import capo_neptunedata.types.outgoing_edge_labels

        out["distinct_outgoing_edge_labels"] = (
            capo_neptunedata.types.outgoing_edge_labels._deserialize_json(
                data["distinctOutgoingEdgeLabels"]
            )
        )
    return out
