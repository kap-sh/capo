"""Generated from Smithy shape ``com.amazonaws.sagemaker#NotebookInstanceSortOrder``."""

from typing import Literal, TypeAlias

NotebookInstanceSortOrder: TypeAlias = Literal[
    "Ascending",
    "Descending",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: NotebookInstanceSortOrder) -> str:
    return value
