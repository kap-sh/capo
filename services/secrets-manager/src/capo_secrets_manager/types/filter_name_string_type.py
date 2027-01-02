"""Generated from Smithy shape ``com.amazonaws.secretsmanager#FilterNameStringType``."""

from typing import Literal, TypeAlias

FilterNameStringType: TypeAlias = Literal[
    "description",
    "name",
    "tag-key",
    "tag-value",
    "primary-region",
    "owning-service",
    "all",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FilterNameStringType) -> str:
    return value
