"""Generated from Smithy shape ``com.amazonaws.sagemaker#ImageVersionSortOrder``."""

from typing import Literal, TypeAlias

ImageVersionSortOrder: TypeAlias = Literal[
    "ASCENDING",
    "DESCENDING",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ImageVersionSortOrder) -> str:
    return value
