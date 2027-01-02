"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#InstanceArns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.instance_arn

InstanceArns: TypeAlias = list["capo_compute_optimizer.types.instance_arn.InstanceArn"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: InstanceArns) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: InstanceArns) -> list:
    return list(value)
