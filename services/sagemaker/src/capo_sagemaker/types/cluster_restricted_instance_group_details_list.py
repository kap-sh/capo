"""Generated from Smithy shape ``com.amazonaws.sagemaker#ClusterRestrictedInstanceGroupDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_restricted_instance_group_details

ClusterRestrictedInstanceGroupDetailsList: TypeAlias = list[
    "capo_sagemaker.types.cluster_restricted_instance_group_details.ClusterRestrictedInstanceGroupDetails"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ClusterRestrictedInstanceGroupDetailsList:
    import capo_sagemaker.types.cluster_restricted_instance_group_details

    out: ClusterRestrictedInstanceGroupDetailsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.cluster_restricted_instance_group_details._deserialize_aws_json_1_1(
                item
            )
        )
    return out
