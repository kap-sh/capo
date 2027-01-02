"""Generated from Smithy shape ``com.amazonaws.sagemaker#ClusterInstanceTypeDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_instance_type_detail

ClusterInstanceTypeDetails: TypeAlias = list[
    "capo_sagemaker.types.cluster_instance_type_detail.ClusterInstanceTypeDetail"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ClusterInstanceTypeDetails:
    import capo_sagemaker.types.cluster_instance_type_detail

    out: ClusterInstanceTypeDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.cluster_instance_type_detail._deserialize_aws_json_1_1(
                item
            )
        )
    return out
