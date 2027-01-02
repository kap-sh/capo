"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#Order``."""

from typing import Literal, TypeAlias

Order: TypeAlias = Literal[
    "Asc",
    "Desc",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Order) -> str:
    return value
