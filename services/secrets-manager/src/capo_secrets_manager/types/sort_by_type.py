"""Generated from Smithy shape ``com.amazonaws.secretsmanager#SortByType``."""

from typing import Literal, TypeAlias

SortByType: TypeAlias = Literal[
    "created-date",
    "last-accessed-date",
    "last-changed-date",
    "name",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SortByType) -> str:
    return value
