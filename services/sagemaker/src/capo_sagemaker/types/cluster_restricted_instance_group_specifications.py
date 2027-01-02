"""Generated from Smithy shape ``com.amazonaws.sagemaker#ClusterRestrictedInstanceGroupSpecifications``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_restricted_instance_group_specification

ClusterRestrictedInstanceGroupSpecifications: TypeAlias = list[
    "capo_sagemaker.types.cluster_restricted_instance_group_specification.ClusterRestrictedInstanceGroupSpecification"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: ClusterRestrictedInstanceGroupSpecifications,
) -> list:
    import capo_sagemaker.types.cluster_restricted_instance_group_specification

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.cluster_restricted_instance_group_specification._serialize_aws_json_1_1(
                item
            )
        )
    return out
