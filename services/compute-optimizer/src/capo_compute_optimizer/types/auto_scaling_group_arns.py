"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#AutoScalingGroupArns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.auto_scaling_group_arn

AutoScalingGroupArns: TypeAlias = list[
    "capo_compute_optimizer.types.auto_scaling_group_arn.AutoScalingGroupArn"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AutoScalingGroupArns) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AutoScalingGroupArns) -> list:
    return list(value)
