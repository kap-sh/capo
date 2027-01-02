"""Generated from Smithy shape ``com.amazonaws.dynamodb#BackupTypeFilter``."""

from typing import Literal, TypeAlias

BackupTypeFilter: TypeAlias = Literal[
    "USER",
    "SYSTEM",
    "AWS_BACKUP",
    "ALL",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BackupTypeFilter) -> str:
    return value
