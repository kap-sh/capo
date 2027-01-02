"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#SubnetIdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.string

SubnetIdentifierList: TypeAlias = list[
    "capo_database_migration_service.types.string.String"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SubnetIdentifierList) -> list:
    return list(value)
