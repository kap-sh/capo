"""Generated from Smithy shape ``com.amazonaws.glue#EdgeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.edge

EdgeList: TypeAlias = list["capo_glue.types.edge.Edge"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EdgeList:
    import capo_glue.types.edge

    out: EdgeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.edge._deserialize_aws_json_1_1(item))
    return out
