"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListCompilationJobsSortBy``."""

from typing import Literal, TypeAlias

ListCompilationJobsSortBy: TypeAlias = Literal[
    "Name",
    "CreationTime",
    "Status",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListCompilationJobsSortBy) -> str:
    return value
