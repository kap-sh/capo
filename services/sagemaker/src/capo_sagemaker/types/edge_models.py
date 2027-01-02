"""Generated from Smithy shape ``com.amazonaws.sagemaker#EdgeModels``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.edge_model

EdgeModels: TypeAlias = list["capo_sagemaker.types.edge_model.EdgeModel"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EdgeModels:
    import capo_sagemaker.types.edge_model

    out: EdgeModels = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker.types.edge_model._deserialize_aws_json_1_1(item))
    return out
