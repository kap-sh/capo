"""Generated from Smithy shape ``com.amazonaws.ecs#DesiredStatus``."""

from typing import Literal, TypeAlias

DesiredStatus: TypeAlias = Literal[
    "RUNNING",
    "PENDING",
    "STOPPED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DesiredStatus) -> str:
    return value
