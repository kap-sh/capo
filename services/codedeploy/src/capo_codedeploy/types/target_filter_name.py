"""Generated from Smithy shape ``com.amazonaws.codedeploy#TargetFilterName``."""

from typing import Literal, TypeAlias

TargetFilterName: TypeAlias = Literal[
    "TargetStatus",
    "ServerInstanceLabel",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TargetFilterName) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TargetFilterName) -> str:
    return value
