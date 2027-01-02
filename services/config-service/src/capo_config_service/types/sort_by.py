"""Generated from Smithy shape ``com.amazonaws.configservice#SortBy``."""

from typing import Literal, TypeAlias

SortBy: TypeAlias = Literal["SCORE",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SortBy) -> str:
    return value
