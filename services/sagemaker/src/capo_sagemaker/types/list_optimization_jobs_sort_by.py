"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListOptimizationJobsSortBy``."""

from typing import Literal, TypeAlias

ListOptimizationJobsSortBy: TypeAlias = Literal[
    "Name",
    "CreationTime",
    "Status",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListOptimizationJobsSortBy) -> str:
    return value
