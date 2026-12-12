"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#TestRunReasonCode``."""

from typing import Literal, TypeAlias, cast

TestRunReasonCode: TypeAlias = Literal[
    "SUCCESS_CRITERIA_NOT_MET",
    "PERMISSION_DENIED",
    "INVALID_CONFIGURATION",
    "STOP_CONDITION_NOT_OK",
    "TARGET_NOT_FOUND",
    "QUOTA_EXCEEDED",
    "POLICY_NOT_CONFIGURED",
    "POLICY_RTO_MISMATCH",
    "TIMEOUT",
    "INTERNAL_ERROR",
]


# --- restJson1 ser/de ---
def serialize_json(value: TestRunReasonCode) -> str:
    return value


def deserialize_json(data: str) -> TestRunReasonCode:
    return cast(TestRunReasonCode, data)
