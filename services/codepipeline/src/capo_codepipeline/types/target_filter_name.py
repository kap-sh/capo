"""Generated from Smithy shape ``com.amazonaws.codepipeline#TargetFilterName``."""

from typing import Literal, TypeAlias

TargetFilterName: TypeAlias = Literal["TARGET_STATUS",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TargetFilterName) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TargetFilterName) -> str:
    return value
