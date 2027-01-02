"""Generated from Smithy shape ``com.amazonaws.glue#ExecutionStatus``."""

from typing import Literal, TypeAlias, cast

ExecutionStatus: TypeAlias = Literal[
    "FAILED",
    "STARTED",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> ExecutionStatus:
    return cast(ExecutionStatus, data)
