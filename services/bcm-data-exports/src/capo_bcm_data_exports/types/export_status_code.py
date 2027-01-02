"""Generated from Smithy shape ``com.amazonaws.bcmdataexports#ExportStatusCode``."""

from typing import Literal, TypeAlias, cast

ExportStatusCode: TypeAlias = Literal[
    "HEALTHY",
    "UNHEALTHY",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> ExportStatusCode:
    return cast(ExportStatusCode, data)
