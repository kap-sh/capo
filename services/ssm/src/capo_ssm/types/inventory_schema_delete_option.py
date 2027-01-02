"""Generated from Smithy shape ``com.amazonaws.ssm#InventorySchemaDeleteOption``."""

from typing import Literal, TypeAlias

InventorySchemaDeleteOption: TypeAlias = Literal[
    "DisableSchema",
    "DeleteSchema",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InventorySchemaDeleteOption) -> str:
    return value
