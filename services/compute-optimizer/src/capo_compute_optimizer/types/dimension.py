"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#Dimension``."""

from typing import Literal, TypeAlias

Dimension: TypeAlias = Literal[
    "SavingsValue",
    "SavingsValueAfterDiscount",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Dimension) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Dimension) -> str:
    return value
