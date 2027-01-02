"""Generated from Smithy shape ``com.amazonaws.sagemaker#Edges``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.edge

Edges: TypeAlias = list["capo_sagemaker.types.edge.Edge"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Edges:
    import capo_sagemaker.types.edge

    out: Edges = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker.types.edge._deserialize_aws_json_1_1(item))
    return out
