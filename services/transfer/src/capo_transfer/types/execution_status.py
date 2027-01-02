"""Generated from Smithy shape ``com.amazonaws.transfer#ExecutionStatus``."""

from typing import Literal, TypeAlias, cast

ExecutionStatus: TypeAlias = Literal[
    "IN_PROGRESS",
    "COMPLETED",
    "EXCEPTION",
    "HANDLING_EXCEPTION",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> ExecutionStatus:
    return cast(ExecutionStatus, data)
