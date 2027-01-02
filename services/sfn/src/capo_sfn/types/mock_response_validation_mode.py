"""Generated from Smithy shape ``com.amazonaws.sfn#MockResponseValidationMode``."""

from typing import Literal, TypeAlias

MockResponseValidationMode: TypeAlias = Literal[
    "STRICT",
    "PRESENT",
    "NONE",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: MockResponseValidationMode) -> str:
    return value
