"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelCardSortBy``."""

from typing import Literal, TypeAlias

ModelCardSortBy: TypeAlias = Literal[
    "Name",
    "CreationTime",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModelCardSortBy) -> str:
    return value
