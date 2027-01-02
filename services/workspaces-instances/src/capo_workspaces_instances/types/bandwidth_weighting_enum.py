"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#BandwidthWeightingEnum``."""

from typing import Literal, TypeAlias

BandwidthWeightingEnum: TypeAlias = Literal[
    "default",
    "vpc-1",
    "ebs-1",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BandwidthWeightingEnum) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BandwidthWeightingEnum) -> str:
    return value
