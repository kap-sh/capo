"""Generated from Smithy shape ``com.amazonaws.ssm#InventoryQueryOperatorType``."""

from typing import Literal, TypeAlias

InventoryQueryOperatorType: TypeAlias = Literal[
    "Equal",
    "NotEqual",
    "BeginWith",
    "LessThan",
    "GreaterThan",
    "Exists",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InventoryQueryOperatorType) -> str:
    return value
