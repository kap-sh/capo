"""Generated from Smithy shape ``com.amazonaws.pi#PeriodAlignment``."""

from typing import Literal, TypeAlias

PeriodAlignment: TypeAlias = Literal[
    "END_TIME",
    "START_TIME",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PeriodAlignment) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PeriodAlignment) -> str:
    return value
