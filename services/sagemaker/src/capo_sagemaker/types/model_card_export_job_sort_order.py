"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelCardExportJobSortOrder``."""

from typing import Literal, TypeAlias

ModelCardExportJobSortOrder: TypeAlias = Literal[
    "Ascending",
    "Descending",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModelCardExportJobSortOrder) -> str:
    return value
