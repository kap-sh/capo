"""Generated from Smithy shape ``com.amazonaws.ecs#TaskDefinitionField``."""

from typing import Literal, TypeAlias

TaskDefinitionField: TypeAlias = Literal["TAGS",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TaskDefinitionField) -> str:
    return value
