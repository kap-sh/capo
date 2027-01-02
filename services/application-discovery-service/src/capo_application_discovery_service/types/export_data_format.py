"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#ExportDataFormat``."""

from typing import Literal, TypeAlias

ExportDataFormat: TypeAlias = Literal["CSV",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ExportDataFormat) -> str:
    return value
