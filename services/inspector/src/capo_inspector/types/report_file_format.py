"""Generated from Smithy shape ``com.amazonaws.inspector#ReportFileFormat``."""

from typing import Literal, TypeAlias

ReportFileFormat: TypeAlias = Literal[
    "HTML",
    "PDF",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ReportFileFormat) -> str:
    return value
