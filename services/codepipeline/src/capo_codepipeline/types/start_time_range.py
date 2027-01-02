"""Generated from Smithy shape ``com.amazonaws.codepipeline#StartTimeRange``."""

from typing import Literal, TypeAlias

StartTimeRange: TypeAlias = Literal[
    "Latest",
    "All",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StartTimeRange) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StartTimeRange) -> str:
    return value
