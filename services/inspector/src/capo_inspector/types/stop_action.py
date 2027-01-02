"""Generated from Smithy shape ``com.amazonaws.inspector#StopAction``."""

from typing import Literal, TypeAlias

StopAction: TypeAlias = Literal[
    "START_EVALUATION",
    "SKIP_EVALUATION",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StopAction) -> str:
    return value
