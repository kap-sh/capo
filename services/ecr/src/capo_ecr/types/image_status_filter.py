"""Generated from Smithy shape ``com.amazonaws.ecr#ImageStatusFilter``."""

from typing import Literal, TypeAlias

ImageStatusFilter: TypeAlias = Literal[
    "ACTIVE",
    "ARCHIVED",
    "ACTIVATING",
    "ANY",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ImageStatusFilter) -> str:
    return value
