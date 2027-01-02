"""Generated from Smithy shape ``com.amazonaws.glue#DagEdges``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.code_gen_edge

DagEdges: TypeAlias = list["capo_glue.types.code_gen_edge.CodeGenEdge"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DagEdges) -> list:
    import capo_glue.types.code_gen_edge

    out: list = []
    for item in value:
        out.append(capo_glue.types.code_gen_edge._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> DagEdges:
    import capo_glue.types.code_gen_edge

    out: DagEdges = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.code_gen_edge._deserialize_aws_json_1_1(item))
    return out
