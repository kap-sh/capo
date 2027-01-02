"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#EventCategoryGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.event_category_group

EventCategoryGroupList: TypeAlias = list[
    "capo_database_migration_service.types.event_category_group.EventCategoryGroup"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EventCategoryGroupList:
    import capo_database_migration_service.types.event_category_group

    out: EventCategoryGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.event_category_group._deserialize_aws_json_1_1(
                item
            )
        )
    return out
