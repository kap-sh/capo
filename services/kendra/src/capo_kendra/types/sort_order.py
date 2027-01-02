"""Generated from Smithy shape ``com.amazonaws.kendra#SortOrder``."""

from typing import Literal, TypeAlias

SortOrder: TypeAlias = Literal[
    "DESC",
    "ASC",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SortOrder) -> str:
    return value
