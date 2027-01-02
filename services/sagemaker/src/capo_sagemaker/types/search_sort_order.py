"""Generated from Smithy shape ``com.amazonaws.sagemaker#SearchSortOrder``."""

from typing import Literal, TypeAlias

SearchSortOrder: TypeAlias = Literal[
    "Ascending",
    "Descending",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SearchSortOrder) -> str:
    return value
