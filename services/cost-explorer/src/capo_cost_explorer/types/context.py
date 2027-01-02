"""Generated from Smithy shape ``com.amazonaws.costexplorer#Context``."""

from typing import Literal, TypeAlias

Context: TypeAlias = Literal[
    "COST_AND_USAGE",
    "RESERVATIONS",
    "SAVINGS_PLANS",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Context) -> str:
    return value
