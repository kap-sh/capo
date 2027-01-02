"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#Order``."""

from typing import Literal, TypeAlias

Order: TypeAlias = Literal[
    "Asc",
    "Desc",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Order) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Order) -> str:
    return value
