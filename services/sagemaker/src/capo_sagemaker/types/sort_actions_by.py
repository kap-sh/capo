"""Generated from Smithy shape ``com.amazonaws.sagemaker#SortActionsBy``."""

from typing import Literal, TypeAlias

SortActionsBy: TypeAlias = Literal[
    "Name",
    "CreationTime",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SortActionsBy) -> str:
    return value
