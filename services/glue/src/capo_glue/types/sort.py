"""Generated from Smithy shape ``com.amazonaws.glue#Sort``."""

from typing import Literal, TypeAlias

Sort: TypeAlias = Literal[
    "ASC",
    "DESC",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Sort) -> str:
    return value
