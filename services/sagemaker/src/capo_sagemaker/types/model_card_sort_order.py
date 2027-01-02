"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelCardSortOrder``."""

from typing import Literal, TypeAlias

ModelCardSortOrder: TypeAlias = Literal[
    "Ascending",
    "Descending",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModelCardSortOrder) -> str:
    return value
