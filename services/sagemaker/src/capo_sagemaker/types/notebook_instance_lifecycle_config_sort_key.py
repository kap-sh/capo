"""Generated from Smithy shape ``com.amazonaws.sagemaker#NotebookInstanceLifecycleConfigSortKey``."""

from typing import Literal, TypeAlias

NotebookInstanceLifecycleConfigSortKey: TypeAlias = Literal[
    "Name",
    "CreationTime",
    "LastModifiedTime",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: NotebookInstanceLifecycleConfigSortKey) -> str:
    return value
