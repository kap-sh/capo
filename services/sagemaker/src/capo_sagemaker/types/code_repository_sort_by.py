"""Generated from Smithy shape ``com.amazonaws.sagemaker#CodeRepositorySortBy``."""

from typing import Literal, TypeAlias

CodeRepositorySortBy: TypeAlias = Literal[
    "Name",
    "CreationTime",
    "LastModifiedTime",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CodeRepositorySortBy) -> str:
    return value
