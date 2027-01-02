"""Generated from Smithy shape ``com.amazonaws.glue#SortDirectionType``."""

from typing import Literal, TypeAlias

SortDirectionType: TypeAlias = Literal[
    "DESCENDING",
    "ASCENDING",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SortDirectionType) -> str:
    return value
