"""Generated from Smithy shape ``com.amazonaws.gamelift#AcceptanceType``."""

from typing import Literal, TypeAlias

AcceptanceType: TypeAlias = Literal[
    "ACCEPT",
    "REJECT",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AcceptanceType) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AcceptanceType) -> str:
    return value
