"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#VolumeArns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.volume_arn

VolumeArns: TypeAlias = list["capo_compute_optimizer.types.volume_arn.VolumeArn"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: VolumeArns) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: VolumeArns) -> list:
    return list(value)
