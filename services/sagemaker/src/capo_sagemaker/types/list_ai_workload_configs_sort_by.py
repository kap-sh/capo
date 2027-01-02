"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListAIWorkloadConfigsSortBy``."""

from typing import Literal, TypeAlias

ListAIWorkloadConfigsSortBy: TypeAlias = Literal[
    "Name",
    "CreationTime",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListAIWorkloadConfigsSortBy) -> str:
    return value
