"""Generated from Smithy shape ``com.amazonaws.pricing#FilterType``."""

from typing import Literal, TypeAlias

FilterType: TypeAlias = Literal[
    "TERM_MATCH",
    "EQUALS",
    "CONTAINS",
    "ANY_OF",
    "NONE_OF",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FilterType) -> str:
    return value
