"""Generated from Smithy shape ``com.amazonaws.codecommit#OrderEnum``."""

from typing import Literal, TypeAlias

OrderEnum: TypeAlias = Literal[
    "ascending",
    "descending",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OrderEnum) -> str:
    return value
