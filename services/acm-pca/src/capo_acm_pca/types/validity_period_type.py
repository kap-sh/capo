"""Generated from Smithy shape ``com.amazonaws.acmpca#ValidityPeriodType``."""

from typing import Literal, TypeAlias

ValidityPeriodType: TypeAlias = Literal[
    "END_DATE",
    "ABSOLUTE",
    "DAYS",
    "MONTHS",
    "YEARS",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ValidityPeriodType) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ValidityPeriodType) -> str:
    return value
