"""Generated from Smithy shape ``com.amazonaws.inspector#ReportType``."""

from typing import Literal, TypeAlias

ReportType: TypeAlias = Literal[
    "FINDING",
    "FULL",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ReportType) -> str:
    return value
