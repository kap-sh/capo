"""Generated from Smithy shape ``com.amazonaws.sagemaker#RetentionType``."""

from typing import Literal, TypeAlias

RetentionType: TypeAlias = Literal[
    "Retain",
    "Delete",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RetentionType) -> str:
    return value
