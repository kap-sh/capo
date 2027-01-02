"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#ReplicationTaskList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.replication_task

ReplicationTaskList: TypeAlias = list[
    "capo_database_migration_service.types.replication_task.ReplicationTask"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ReplicationTaskList:
    import capo_database_migration_service.types.replication_task

    out: ReplicationTaskList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.replication_task._deserialize_aws_json_1_1(
                item
            )
        )
    return out
