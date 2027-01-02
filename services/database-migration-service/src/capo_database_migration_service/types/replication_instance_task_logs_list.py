"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#ReplicationInstanceTaskLogsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.replication_instance_task_log

ReplicationInstanceTaskLogsList: TypeAlias = list[
    "capo_database_migration_service.types.replication_instance_task_log.ReplicationInstanceTaskLog"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ReplicationInstanceTaskLogsList:
    import capo_database_migration_service.types.replication_instance_task_log

    out: ReplicationInstanceTaskLogsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.replication_instance_task_log._deserialize_aws_json_1_1(
                item
            )
        )
    return out
