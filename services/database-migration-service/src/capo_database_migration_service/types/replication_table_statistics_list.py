"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#ReplicationTableStatisticsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.table_statistics

ReplicationTableStatisticsList: TypeAlias = list[
    "capo_database_migration_service.types.table_statistics.TableStatistics"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ReplicationTableStatisticsList:
    import capo_database_migration_service.types.table_statistics

    out: ReplicationTableStatisticsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.table_statistics._deserialize_aws_json_1_1(
                item
            )
        )
    return out
