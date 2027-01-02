"""Generated from Smithy shape ``com.amazonaws.glue#SearchSortOrder``."""

from typing import Literal, TypeAlias

SearchSortOrder: TypeAlias = Literal[
    "ASCENDING",
    "DESCENDING",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SearchSortOrder) -> str:
    return value
