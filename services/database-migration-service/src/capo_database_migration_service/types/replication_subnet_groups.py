"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#ReplicationSubnetGroups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.replication_subnet_group

ReplicationSubnetGroups: TypeAlias = list[
    "capo_database_migration_service.types.replication_subnet_group.ReplicationSubnetGroup"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ReplicationSubnetGroups:
    import capo_database_migration_service.types.replication_subnet_group

    out: ReplicationSubnetGroups = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.replication_subnet_group._deserialize_aws_json_1_1(
                item
            )
        )
    return out
