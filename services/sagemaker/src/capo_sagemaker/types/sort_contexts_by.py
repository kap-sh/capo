"""Generated from Smithy shape ``com.amazonaws.sagemaker#SortContextsBy``."""

from typing import Literal, TypeAlias

SortContextsBy: TypeAlias = Literal[
    "Name",
    "CreationTime",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SortContextsBy) -> str:
    return value
