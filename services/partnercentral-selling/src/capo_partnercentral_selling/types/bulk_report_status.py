"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#BulkReportStatus``."""

from typing import Literal, TypeAlias, cast

"""Status of report-file generation."""
BulkReportStatus: TypeAlias = Literal[
    "NOT_STARTED",
    "IN_PROGRESS",
    "AVAILABLE",
    "FAILED",
    "EXPIRED",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> BulkReportStatus:
    return cast(BulkReportStatus, data)
