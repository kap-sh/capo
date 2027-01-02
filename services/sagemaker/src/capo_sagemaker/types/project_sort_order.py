"""Generated from Smithy shape ``com.amazonaws.sagemaker#ProjectSortOrder``."""

from typing import Literal, TypeAlias

ProjectSortOrder: TypeAlias = Literal[
    "Ascending",
    "Descending",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ProjectSortOrder) -> str:
    return value
