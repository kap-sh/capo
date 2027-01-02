"""Generated from Smithy shape ``com.amazonaws.gamelift#ListComputeInputStatus``."""

from typing import Literal, TypeAlias

ListComputeInputStatus: TypeAlias = Literal[
    "ACTIVE",
    "IMPAIRED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListComputeInputStatus) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListComputeInputStatus) -> str:
    return value
