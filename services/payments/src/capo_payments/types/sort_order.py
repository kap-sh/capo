"""Generated from Smithy shape ``com.amazonaws.payments#SortOrder``."""

from typing import Literal, TypeAlias

SortOrder: TypeAlias = Literal[
    "ASCENDING",
    "DESCENDING",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: SortOrder) -> str:
    return value
