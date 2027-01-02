"""Generated from Smithy shape ``com.amazonaws.sagemaker#ProjectSortBy``."""

from typing import Literal, TypeAlias

ProjectSortBy: TypeAlias = Literal[
    "Name",
    "CreationTime",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ProjectSortBy) -> str:
    return value
