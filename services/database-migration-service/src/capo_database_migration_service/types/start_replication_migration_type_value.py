"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#StartReplicationMigrationTypeValue``."""

from typing import Literal, TypeAlias

StartReplicationMigrationTypeValue: TypeAlias = Literal[
    "reload-target",
    "resume-processing",
    "start-replication",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StartReplicationMigrationTypeValue) -> str:
    return value
