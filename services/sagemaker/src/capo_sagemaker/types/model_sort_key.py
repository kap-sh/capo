"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelSortKey``."""

from typing import Literal, TypeAlias

ModelSortKey: TypeAlias = Literal[
    "Name",
    "CreationTime",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModelSortKey) -> str:
    return value
