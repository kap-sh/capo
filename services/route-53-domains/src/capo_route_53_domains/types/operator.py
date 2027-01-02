"""Generated from Smithy shape ``com.amazonaws.route53domains#Operator``."""

from typing import Literal, TypeAlias

Operator: TypeAlias = Literal[
    "LE",
    "GE",
    "BEGINS_WITH",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Operator) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Operator) -> str:
    return value
