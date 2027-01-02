"""Generated from Smithy shape ``com.amazonaws.batch#NodeProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.integer
    import capo_batch.types.node_range_properties


class NodeProperties(TypedDict, closed=True):
    num_nodes: NotRequired["capo_batch.types.integer.Integer"]
    """<p>The number of nodes that are associated with a multi-node parallel job.</p>"""
    main_node: NotRequired["capo_batch.types.integer.Integer"]
    """<p>Specifies the node index for the main node of a multi-node parallel job. This node index value must be fewer than the number of nodes.</p>"""
    node_range_properties: NotRequired[
        "capo_batch.types.node_range_properties.NodeRangeProperties"
    ]
    """<p>A list of node ranges and their properties that are associated with a multi-node parallel job.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: NodeProperties) -> dict:
    out: dict = {}
    if "num_nodes" in value:
        out["numNodes"] = value["num_nodes"]
    if "main_node" in value:
        out["mainNode"] = value["main_node"]
    if "node_range_properties" in value:
        import capo_batch.types.node_range_properties

        out["nodeRangeProperties"] = (
            capo_batch.types.node_range_properties._serialize_json(
                value["node_range_properties"]
            )
        )
    return out


def _deserialize_json(data: dict) -> NodeProperties:
    out: NodeProperties = {}  # type: ignore[typeddict-item]
    if data.get("numNodes") is not None:
        out["num_nodes"] = data["numNodes"]
    if data.get("mainNode") is not None:
        out["main_node"] = data["mainNode"]
    if data.get("nodeRangeProperties") is not None:
        import capo_batch.types.node_range_properties

        out["node_range_properties"] = (
            capo_batch.types.node_range_properties._deserialize_json(
                data["nodeRangeProperties"]
            )
        )
    return out
