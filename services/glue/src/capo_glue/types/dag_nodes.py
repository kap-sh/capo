"""Generated from Smithy shape ``com.amazonaws.glue#DagNodes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.code_gen_node

DagNodes: TypeAlias = list["capo_glue.types.code_gen_node.CodeGenNode"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DagNodes) -> list:
    import capo_glue.types.code_gen_node

    out: list = []
    for item in value:
        out.append(capo_glue.types.code_gen_node._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> DagNodes:
    import capo_glue.types.code_gen_node

    out: DagNodes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.code_gen_node._deserialize_aws_json_1_1(item))
    return out
