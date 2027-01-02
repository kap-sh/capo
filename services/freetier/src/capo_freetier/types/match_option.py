"""Generated from Smithy shape ``com.amazonaws.freetier#MatchOption``."""

from typing import Literal, TypeAlias

MatchOption: TypeAlias = Literal[
    "EQUALS",
    "STARTS_WITH",
    "ENDS_WITH",
    "CONTAINS",
    "GREATER_THAN_OR_EQUAL",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: MatchOption) -> str:
    return value
