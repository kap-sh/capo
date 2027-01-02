"""Generated from Smithy shape ``com.amazonaws.sagemaker#SortMlflowAppBy``."""

from typing import Literal, TypeAlias

SortMlflowAppBy: TypeAlias = Literal[
    "Name",
    "CreationTime",
    "Status",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SortMlflowAppBy) -> str:
    return value
