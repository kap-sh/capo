"""Generated from Smithy shape ``com.amazonaws.sagemaker#SortBy``."""

from typing import Literal, TypeAlias

SortBy: TypeAlias = Literal[
    "Name",
    "CreationTime",
    "Status",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SortBy) -> str:
    return value
