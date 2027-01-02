"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#EnrollmentFilterName``."""

from typing import Literal, TypeAlias

EnrollmentFilterName: TypeAlias = Literal["Status",]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: EnrollmentFilterName) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: EnrollmentFilterName) -> str:
    return value
