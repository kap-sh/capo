"""Generated from Smithy shape ``com.amazonaws.codedeploy#AutoScalingGroupNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codedeploy.types.auto_scaling_group_name

AutoScalingGroupNameList: TypeAlias = list[
    "capo_codedeploy.types.auto_scaling_group_name.AutoScalingGroupName"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AutoScalingGroupNameList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> AutoScalingGroupNameList:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AutoScalingGroupNameList) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> AutoScalingGroupNameList:
    return [item for item in data if item is not None]
