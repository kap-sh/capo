"""Generated from Smithy shape ``com.amazonaws.codepipeline#ConditionType``."""

from typing import Literal, TypeAlias

ConditionType: TypeAlias = Literal[
    "BEFORE_ENTRY",
    "ON_SUCCESS",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ConditionType) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ConditionType) -> str:
    return value
