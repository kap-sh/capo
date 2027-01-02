"""Generated from Smithy shape ``com.amazonaws.ssm#StopType``."""

from typing import Literal, TypeAlias

StopType: TypeAlias = Literal[
    "Complete",
    "Cancel",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StopType) -> str:
    return value
