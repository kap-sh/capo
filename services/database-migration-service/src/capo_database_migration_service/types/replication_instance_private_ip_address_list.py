"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#ReplicationInstancePrivateIpAddressList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.string

ReplicationInstancePrivateIpAddressList: TypeAlias = list[
    "capo_database_migration_service.types.string.String"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ReplicationInstancePrivateIpAddressList:
    return [item for item in data if item is not None]
