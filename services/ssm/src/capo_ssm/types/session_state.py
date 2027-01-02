"""Generated from Smithy shape ``com.amazonaws.ssm#SessionState``."""

from typing import Literal, TypeAlias

SessionState: TypeAlias = Literal[
    "Active",
    "History",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SessionState) -> str:
    return value
