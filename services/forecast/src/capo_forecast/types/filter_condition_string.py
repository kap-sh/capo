"""Generated from Smithy shape ``com.amazonaws.forecast#FilterConditionString``."""

from typing import Literal, TypeAlias

FilterConditionString: TypeAlias = Literal[
    "IS",
    "IS_NOT",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FilterConditionString) -> str:
    return value
