"""Generated from Smithy shape ``com.amazonaws.secretsmanager#SortOrderType``."""

from typing import Literal, TypeAlias

SortOrderType: TypeAlias = Literal[
    "asc",
    "desc",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SortOrderType) -> str:
    return value
