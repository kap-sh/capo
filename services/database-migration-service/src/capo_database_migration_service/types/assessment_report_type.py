"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#AssessmentReportType``."""

from typing import Literal, TypeAlias

AssessmentReportType: TypeAlias = Literal[
    "pdf",
    "csv",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AssessmentReportType) -> str:
    return value
