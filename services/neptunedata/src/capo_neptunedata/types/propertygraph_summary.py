"""Generated from Smithy shape ``com.amazonaws.neptunedata#PropertygraphSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptunedata.types.edge_labels
    import capo_neptunedata.types.edge_structures
    import capo_neptunedata.types.long_valued_map_list
    import capo_neptunedata.types.node_labels
    import capo_neptunedata.types.node_structures


class PropertygraphSummary(TypedDict, closed=True):
    num_nodes: NotRequired["int"]
    """<p>The number of nodes in the graph.</p>"""
    num_edges: NotRequired["int"]
    """<p>The number of edges in the graph.</p>"""
    num_node_labels: NotRequired["int"]
    """<p>The number of distinct node labels in the graph.</p>"""
    num_edge_labels: NotRequired["int"]
    """<p>The number of distinct edge labels in the graph.</p>"""
    node_labels: NotRequired["capo_neptunedata.types.node_labels.NodeLabels"]
    """<p>A list of the distinct node labels in the graph.</p>"""
    edge_labels: NotRequired["capo_neptunedata.types.edge_labels.EdgeLabels"]
    """<p>A list of the distinct edge labels in the graph.</p>"""
    num_node_properties: NotRequired["int"]
    """<p>A list of the distinct node properties in the graph, along with the count of nodes where each property is used.</p>"""
    num_edge_properties: NotRequired["int"]
    """<p>The number of distinct edge properties in the graph.</p>"""
    node_properties: NotRequired[
        "capo_neptunedata.types.long_valued_map_list.LongValuedMapList"
    ]
    """<p>The number of distinct node properties in the graph.</p>"""
    edge_properties: NotRequired[
        "capo_neptunedata.types.long_valued_map_list.LongValuedMapList"
    ]
    """<p>A list of the distinct edge properties in the graph, along with the count of edges where each property is used.</p>"""
    total_node_property_values: NotRequired["int"]
    """<p>The total number of usages of all node properties.</p>"""
    total_edge_property_values: NotRequired["int"]
    """<p>The total number of usages of all edge properties.</p>"""
    node_structures: NotRequired[
        "capo_neptunedata.types.node_structures.NodeStructures"
    ]
    """<p>This field is only present when the requested mode is <code>DETAILED</code>. It contains a list of node structures.</p>"""
    edge_structures: NotRequired[
        "capo_neptunedata.types.edge_structures.EdgeStructures"
    ]
    """<p>This field is only present when the requested mode is <code>DETAILED</code>. It contains a list of edge structures.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PropertygraphSummary:
    out: PropertygraphSummary = {}  # type: ignore[typeddict-item]
    if data.get("numNodes") is not None:
        out["num_nodes"] = data["numNodes"]
    if data.get("numEdges") is not None:
        out["num_edges"] = data["numEdges"]
    if data.get("numNodeLabels") is not None:
        out["num_node_labels"] = data["numNodeLabels"]
    if data.get("numEdgeLabels") is not None:
        out["num_edge_labels"] = data["numEdgeLabels"]
    if data.get("nodeLabels") is not None:
        import capo_neptunedata.types.node_labels

        out["node_labels"] = capo_neptunedata.types.node_labels._deserialize_json(
            data["nodeLabels"]
        )
    if data.get("edgeLabels") is not None:
        import capo_neptunedata.types.edge_labels

        out["edge_labels"] = capo_neptunedata.types.edge_labels._deserialize_json(
            data["edgeLabels"]
        )
    if data.get("numNodeProperties") is not None:
        out["num_node_properties"] = data["numNodeProperties"]
    if data.get("numEdgeProperties") is not None:
        out["num_edge_properties"] = data["numEdgeProperties"]
    if data.get("nodeProperties") is not None:
        import capo_neptunedata.types.long_valued_map_list

        out["node_properties"] = (
            capo_neptunedata.types.long_valued_map_list._deserialize_json(
                data["nodeProperties"]
            )
        )
    if data.get("edgeProperties") is not None:
        import capo_neptunedata.types.long_valued_map_list

        out["edge_properties"] = (
            capo_neptunedata.types.long_valued_map_list._deserialize_json(
                data["edgeProperties"]
            )
        )
    if data.get("totalNodePropertyValues") is not None:
        out["total_node_property_values"] = data["totalNodePropertyValues"]
    if data.get("totalEdgePropertyValues") is not None:
        out["total_edge_property_values"] = data["totalEdgePropertyValues"]
    if data.get("nodeStructures") is not None:
        import capo_neptunedata.types.node_structures

        out["node_structures"] = (
            capo_neptunedata.types.node_structures._deserialize_json(
                data["nodeStructures"]
            )
        )
    if data.get("edgeStructures") is not None:
        import capo_neptunedata.types.edge_structures

        out["edge_structures"] = (
            capo_neptunedata.types.edge_structures._deserialize_json(
                data["edgeStructures"]
            )
        )
    return out
