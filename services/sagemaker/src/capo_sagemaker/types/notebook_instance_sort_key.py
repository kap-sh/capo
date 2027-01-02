"""Generated from Smithy shape ``com.amazonaws.sagemaker#NotebookInstanceSortKey``."""

from typing import Literal, TypeAlias

NotebookInstanceSortKey: TypeAlias = Literal[
    "Name",
    "CreationTime",
    "Status",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: NotebookInstanceSortKey) -> str:
    return value
