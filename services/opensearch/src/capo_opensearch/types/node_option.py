"""Generated from Smithy shape ``com.amazonaws.opensearch#NodeOption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.node_config
    import capo_opensearch.types.node_options_node_type


class NodeOption(TypedDict, closed=True):
    node_type: NotRequired[
        "capo_opensearch.types.node_options_node_type.NodeOptionsNodeType"
    ]
    """<p>Defines the type of node, such as coordinating nodes.</p>"""
    node_config: NotRequired["capo_opensearch.types.node_config.NodeConfig"]
    """<p>Configuration options for defining the setup of any node type.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: NodeOption) -> dict:
    out: dict = {}
    if "node_type" in value:
        import capo_opensearch.types.node_options_node_type

        out["NodeType"] = capo_opensearch.types.node_options_node_type._serialize_json(
            value["node_type"]
        )
    if "node_config" in value:
        import capo_opensearch.types.node_config

        out["NodeConfig"] = capo_opensearch.types.node_config._serialize_json(
            value["node_config"]
        )
    return out


def _deserialize_json(data: dict) -> NodeOption:
    out: NodeOption = {}  # type: ignore[typeddict-item]
    if data.get("NodeType") is not None:
        import capo_opensearch.types.node_options_node_type

        out["node_type"] = (
            capo_opensearch.types.node_options_node_type._deserialize_json(
                data["NodeType"]
            )
        )
    if data.get("NodeConfig") is not None:
        import capo_opensearch.types.node_config

        out["node_config"] = capo_opensearch.types.node_config._deserialize_json(
            data["NodeConfig"]
        )
    return out
