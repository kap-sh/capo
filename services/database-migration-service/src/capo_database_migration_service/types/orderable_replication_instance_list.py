"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#OrderableReplicationInstanceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.orderable_replication_instance

OrderableReplicationInstanceList: TypeAlias = list[
    "capo_database_migration_service.types.orderable_replication_instance.OrderableReplicationInstance"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> OrderableReplicationInstanceList:
    import capo_database_migration_service.types.orderable_replication_instance

    out: OrderableReplicationInstanceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.orderable_replication_instance._deserialize_aws_json_1_1(
                item
            )
        )
    return out
