"""Generated from Smithy shape ``com.amazonaws.sagemaker#ClusterOperationScalingDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_operation_scaling_details

ClusterOperationScalingDetailsList: TypeAlias = list[
    "capo_sagemaker.types.cluster_operation_scaling_details.ClusterOperationScalingDetails"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ClusterOperationScalingDetailsList:
    import capo_sagemaker.types.cluster_operation_scaling_details

    out: ClusterOperationScalingDetailsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.cluster_operation_scaling_details._deserialize_aws_json_1_1(
                item
            )
        )
    return out
