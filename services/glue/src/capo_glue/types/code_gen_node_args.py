"""Generated from Smithy shape ``com.amazonaws.glue#CodeGenNodeArgs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.code_gen_node_arg

CodeGenNodeArgs: TypeAlias = list["capo_glue.types.code_gen_node_arg.CodeGenNodeArg"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CodeGenNodeArgs) -> list:
    import capo_glue.types.code_gen_node_arg

    out: list = []
    for item in value:
        out.append(capo_glue.types.code_gen_node_arg._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> CodeGenNodeArgs:
    import capo_glue.types.code_gen_node_arg

    out: CodeGenNodeArgs = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.code_gen_node_arg._deserialize_aws_json_1_1(item))
    return out
