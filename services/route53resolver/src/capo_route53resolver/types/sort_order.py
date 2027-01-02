"""Generated from Smithy shape ``com.amazonaws.route53resolver#SortOrder``."""

from typing import Literal, TypeAlias

SortOrder: TypeAlias = Literal[
    "ASCENDING",
    "DESCENDING",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SortOrder) -> str:
    return value
