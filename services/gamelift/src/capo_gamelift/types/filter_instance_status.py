"""Generated from Smithy shape ``com.amazonaws.gamelift#FilterInstanceStatus``."""

from typing import Literal, TypeAlias

FilterInstanceStatus: TypeAlias = Literal[
    "ACTIVE",
    "DRAINING",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FilterInstanceStatus) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: FilterInstanceStatus) -> str:
    return value
