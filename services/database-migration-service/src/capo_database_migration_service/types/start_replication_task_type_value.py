"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#StartReplicationTaskTypeValue``."""

from typing import Literal, TypeAlias

StartReplicationTaskTypeValue: TypeAlias = Literal[
    "start-replication",
    "resume-processing",
    "reload-target",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StartReplicationTaskTypeValue) -> str:
    return value
