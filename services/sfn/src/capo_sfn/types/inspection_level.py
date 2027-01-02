"""Generated from Smithy shape ``com.amazonaws.sfn#InspectionLevel``."""

from typing import Literal, TypeAlias

InspectionLevel: TypeAlias = Literal[
    "INFO",
    "DEBUG",
    "TRACE",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: InspectionLevel) -> str:
    return value
