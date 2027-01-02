"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#SortOrder``."""

from typing import Literal, TypeAlias

SortOrder: TypeAlias = Literal[
    "Ascending",
    "Descending",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SortOrder) -> str:
    return value
