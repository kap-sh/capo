"""Generated from Smithy shape ``com.amazonaws.iot#AwsJobAbortCriteriaFailureType``."""

from typing import Literal, TypeAlias

AwsJobAbortCriteriaFailureType: TypeAlias = Literal[
    "FAILED",
    "REJECTED",
    "TIMED_OUT",
    "ALL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsJobAbortCriteriaFailureType) -> str:
    return value
