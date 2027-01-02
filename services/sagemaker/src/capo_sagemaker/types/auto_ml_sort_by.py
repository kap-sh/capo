"""Generated from Smithy shape ``com.amazonaws.sagemaker#AutoMLSortBy``."""

from typing import Literal, TypeAlias

AutoMLSortBy: TypeAlias = Literal[
    "Name",
    "CreationTime",
    "Status",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AutoMLSortBy) -> str:
    return value
