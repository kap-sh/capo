"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#TableStatisticsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.table_statistics

TableStatisticsList: TypeAlias = list[
    "capo_database_migration_service.types.table_statistics.TableStatistics"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TableStatisticsList:
    import capo_database_migration_service.types.table_statistics

    out: TableStatisticsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.table_statistics._deserialize_aws_json_1_1(
                item
            )
        )
    return out
