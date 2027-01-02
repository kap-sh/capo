"""Generated from Smithy shape ``com.amazonaws.frauddetector#ListUpdateMode``."""

from typing import Literal, TypeAlias

ListUpdateMode: TypeAlias = Literal[
    "REPLACE",
    "APPEND",
    "REMOVE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListUpdateMode) -> str:
    return value
