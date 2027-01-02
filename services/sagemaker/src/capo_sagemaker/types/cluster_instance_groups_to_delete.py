"""Generated from Smithy shape ``com.amazonaws.sagemaker#ClusterInstanceGroupsToDelete``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_instance_group_name

ClusterInstanceGroupsToDelete: TypeAlias = list[
    "capo_sagemaker.types.cluster_instance_group_name.ClusterInstanceGroupName"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ClusterInstanceGroupsToDelete) -> list:
    return list(value)
