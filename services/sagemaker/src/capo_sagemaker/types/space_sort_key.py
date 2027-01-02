"""Generated from Smithy shape ``com.amazonaws.sagemaker#SpaceSortKey``."""

from typing import Literal, TypeAlias

SpaceSortKey: TypeAlias = Literal[
    "CreationTime",
    "LastModifiedTime",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SpaceSortKey) -> str:
    return value
