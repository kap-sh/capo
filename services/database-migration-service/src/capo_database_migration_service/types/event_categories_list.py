"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#EventCategoriesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.string

EventCategoriesList: TypeAlias = list[
    "capo_database_migration_service.types.string.String"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EventCategoriesList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> EventCategoriesList:
    return [item for item in data if item is not None]
