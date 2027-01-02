"""Generated from Smithy shape ``com.amazonaws.ssm#ComplianceUploadType``."""

from typing import Literal, TypeAlias

ComplianceUploadType: TypeAlias = Literal[
    "COMPLETE",
    "PARTIAL",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ComplianceUploadType) -> str:
    return value
