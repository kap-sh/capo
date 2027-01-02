"""Generated from Smithy shape ``com.amazonaws.ecs#TaskDefinitionFamilyStatus``."""

from typing import Literal, TypeAlias

TaskDefinitionFamilyStatus: TypeAlias = Literal[
    "ACTIVE",
    "INACTIVE",
    "ALL",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TaskDefinitionFamilyStatus) -> str:
    return value
