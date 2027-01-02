"""Generated from Smithy shape ``com.amazonaws.dax#NodeTypeSpecificValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dax.types.string


class NodeTypeSpecificValue(TypedDict, closed=True):
    node_type: NotRequired["capo_dax.types.string.String"]
    """<p>A node type to which the parameter value applies.</p>"""
    value: NotRequired["capo_dax.types.string.String"]
    """<p>The parameter value for this node type.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> NodeTypeSpecificValue:
    out: NodeTypeSpecificValue = {}  # type: ignore[typeddict-item]
    if data.get("NodeType") is not None:
        out["node_type"] = data["NodeType"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
