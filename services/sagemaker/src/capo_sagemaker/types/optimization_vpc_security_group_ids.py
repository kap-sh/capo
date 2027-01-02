"""Generated from Smithy shape ``com.amazonaws.sagemaker#OptimizationVpcSecurityGroupIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.optimization_vpc_security_group_id

OptimizationVpcSecurityGroupIds: TypeAlias = list[
    "capo_sagemaker.types.optimization_vpc_security_group_id.OptimizationVpcSecurityGroupId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OptimizationVpcSecurityGroupIds) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> OptimizationVpcSecurityGroupIds:
    return [item for item in data if item is not None]
