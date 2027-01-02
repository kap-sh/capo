"""Generated from Smithy shape ``com.amazonaws.servicediscovery#FilterCondition``."""

from typing import Literal, TypeAlias

FilterCondition: TypeAlias = Literal[
    "EQ",
    "IN",
    "BETWEEN",
    "BEGINS_WITH",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FilterCondition) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: FilterCondition) -> str:
    return value
