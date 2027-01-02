"""Generated from Smithy shape ``com.amazonaws.bcmrecommendedactions#MatchOption``."""

from typing import Literal, TypeAlias

MatchOption: TypeAlias = Literal[
    "EQUALS",
    "NOT_EQUALS",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: MatchOption) -> str:
    return value
