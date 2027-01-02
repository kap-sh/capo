"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#ReplicationConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.replication_config

ReplicationConfigList: TypeAlias = list[
    "capo_database_migration_service.types.replication_config.ReplicationConfig"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ReplicationConfigList:
    import capo_database_migration_service.types.replication_config

    out: ReplicationConfigList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.replication_config._deserialize_aws_json_1_1(
                item
            )
        )
    return out
