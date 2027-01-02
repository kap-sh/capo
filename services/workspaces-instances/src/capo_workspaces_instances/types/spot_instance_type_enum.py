"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#SpotInstanceTypeEnum``."""

from typing import Literal, TypeAlias

SpotInstanceTypeEnum: TypeAlias = Literal[
    "one-time",
    "persistent",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SpotInstanceTypeEnum) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SpotInstanceTypeEnum) -> str:
    return value
