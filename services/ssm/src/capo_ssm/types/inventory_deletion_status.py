"""Generated from Smithy shape ``com.amazonaws.ssm#InventoryDeletionStatus``."""

from typing import Literal, TypeAlias, cast

InventoryDeletionStatus: TypeAlias = Literal[
    "InProgress",
    "Complete",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> InventoryDeletionStatus:
    return cast(InventoryDeletionStatus, data)
