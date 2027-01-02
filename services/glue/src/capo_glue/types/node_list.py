"""Generated from Smithy shape ``com.amazonaws.glue#NodeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.node

NodeList: TypeAlias = list["capo_glue.types.node.Node"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> NodeList:
    import capo_glue.types.node

    out: NodeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.node._deserialize_aws_json_1_1(item))
    return out
