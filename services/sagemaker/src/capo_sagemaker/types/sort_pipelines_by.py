"""Generated from Smithy shape ``com.amazonaws.sagemaker#SortPipelinesBy``."""

from typing import Literal, TypeAlias

SortPipelinesBy: TypeAlias = Literal[
    "Name",
    "CreationTime",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SortPipelinesBy) -> str:
    return value
