"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#ReplicationInstancePublicIpAddressList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.string

ReplicationInstancePublicIpAddressList: TypeAlias = list[
    "capo_database_migration_service.types.string.String"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ReplicationInstancePublicIpAddressList:
    return [item for item in data if item is not None]
