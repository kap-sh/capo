"""Generated from Smithy shape ``com.amazonaws.sagemaker#CodeRepositorySortOrder``."""

from typing import Literal, TypeAlias

CodeRepositorySortOrder: TypeAlias = Literal[
    "Ascending",
    "Descending",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CodeRepositorySortOrder) -> str:
    return value
