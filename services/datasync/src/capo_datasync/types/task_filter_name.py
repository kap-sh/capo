"""Generated from Smithy shape ``com.amazonaws.datasync#TaskFilterName``."""

from typing import Literal, TypeAlias

TaskFilterName: TypeAlias = Literal[
    "LocationId",
    "CreationTime",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TaskFilterName) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TaskFilterName) -> str:
    return value
