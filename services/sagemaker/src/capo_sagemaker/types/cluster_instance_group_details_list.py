"""Generated from Smithy shape ``com.amazonaws.sagemaker#ClusterInstanceGroupDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_instance_group_details

ClusterInstanceGroupDetailsList: TypeAlias = list[
    "capo_sagemaker.types.cluster_instance_group_details.ClusterInstanceGroupDetails"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ClusterInstanceGroupDetailsList:
    import capo_sagemaker.types.cluster_instance_group_details

    out: ClusterInstanceGroupDetailsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.cluster_instance_group_details._deserialize_aws_json_1_1(
                item
            )
        )
    return out
