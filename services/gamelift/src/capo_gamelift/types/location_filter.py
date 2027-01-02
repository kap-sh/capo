"""Generated from Smithy shape ``com.amazonaws.gamelift#LocationFilter``."""

from typing import Literal, TypeAlias

LocationFilter: TypeAlias = Literal[
    "AWS",
    "CUSTOM",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LocationFilter) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: LocationFilter) -> str:
    return value
