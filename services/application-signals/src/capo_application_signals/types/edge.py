"""Generated from Smithy shape ``com.amazonaws.applicationsignals#Edge``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_signals.types.connection_type


class Edge(TypedDict, closed=True):
    source_node_id: NotRequired["str"]
    """<p>The identifier of the source node in this edge connection.</p>"""
    destination_node_id: NotRequired["str"]
    """<p>The identifier of the destination node in this edge connection.</p>"""
    duration: NotRequired["float"]
    """<p>The duration or latency associated with this connection, if applicable.</p>"""
    connection_type: NotRequired[
        "capo_application_signals.types.connection_type.ConnectionType"
    ]
    """<p>The type of connection between the nodes, indicating the nature of the relationship.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Edge:
    out: Edge = {}  # type: ignore[typeddict-item]
    if data.get("SourceNodeId") is not None:
        out["source_node_id"] = data["SourceNodeId"]
    if data.get("DestinationNodeId") is not None:
        out["destination_node_id"] = data["DestinationNodeId"]
    if data.get("Duration") is not None:
        out["duration"] = float(data["Duration"])
    if data.get("ConnectionType") is not None:
        import capo_application_signals.types.connection_type

        out["connection_type"] = (
            capo_application_signals.types.connection_type._deserialize_json(
                data["ConnectionType"]
            )
        )
    return out
