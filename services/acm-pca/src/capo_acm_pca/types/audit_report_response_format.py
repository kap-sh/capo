"""Generated from Smithy shape ``com.amazonaws.acmpca#AuditReportResponseFormat``."""

from typing import Literal, TypeAlias

AuditReportResponseFormat: TypeAlias = Literal[
    "JSON",
    "CSV",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AuditReportResponseFormat) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AuditReportResponseFormat) -> str:
    return value
