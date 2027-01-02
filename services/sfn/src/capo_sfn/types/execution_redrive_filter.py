"""Generated from Smithy shape ``com.amazonaws.sfn#ExecutionRedriveFilter``."""

from typing import Literal, TypeAlias

ExecutionRedriveFilter: TypeAlias = Literal[
    "REDRIVEN",
    "NOT_REDRIVEN",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ExecutionRedriveFilter) -> str:
    return value
