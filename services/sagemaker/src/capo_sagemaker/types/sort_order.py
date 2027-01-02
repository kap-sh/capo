"""Generated from Smithy shape ``com.amazonaws.sagemaker#SortOrder``."""

from typing import Literal, TypeAlias

SortOrder: TypeAlias = Literal[
    "Ascending",
    "Descending",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SortOrder) -> str:
    return value
