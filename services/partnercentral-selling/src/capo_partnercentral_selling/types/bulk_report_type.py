"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#BulkReportType``."""

from typing import Literal, TypeAlias, cast

"""Type of report to generate."""
BulkReportType: TypeAlias = Literal[
    "FAILED_RECORDS",
    "ALL_RECORDS",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BulkReportType) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> BulkReportType:
    return cast(BulkReportType, data)
