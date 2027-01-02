"""Generated from Smithy shape ``com.amazonaws.sagemaker#ImageSortOrder``."""

from typing import Literal, TypeAlias

ImageSortOrder: TypeAlias = Literal[
    "ASCENDING",
    "DESCENDING",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ImageSortOrder) -> str:
    return value
