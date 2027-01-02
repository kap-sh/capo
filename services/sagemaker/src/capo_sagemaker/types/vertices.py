"""Generated from Smithy shape ``com.amazonaws.sagemaker#Vertices``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.vertex

Vertices: TypeAlias = list["capo_sagemaker.types.vertex.Vertex"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Vertices:
    import capo_sagemaker.types.vertex

    out: Vertices = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker.types.vertex._deserialize_aws_json_1_1(item))
    return out
