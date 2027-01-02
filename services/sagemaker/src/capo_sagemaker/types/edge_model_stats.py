"""Generated from Smithy shape ``com.amazonaws.sagemaker#EdgeModelStats``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.edge_model_stat

EdgeModelStats: TypeAlias = list["capo_sagemaker.types.edge_model_stat.EdgeModelStat"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EdgeModelStats:
    import capo_sagemaker.types.edge_model_stat

    out: EdgeModelStats = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker.types.edge_model_stat._deserialize_aws_json_1_1(item))
    return out
