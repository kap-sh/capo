"""Generated from Smithy shape ``com.amazonaws.ssm#DeletionMode``."""

from typing import Literal, TypeAlias

DeletionMode: TypeAlias = Literal[
    "RemoveSharing",
    "RollbackMigration",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeletionMode) -> str:
    return value
