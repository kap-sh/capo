"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#EventCategoryGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.event_categories_list
    import capo_database_migration_service.types.string


class EventCategoryGroup(TypedDict, closed=True):
    source_type: NotRequired["capo_database_migration_service.types.string.String"]
    """<p> The type of DMS resource that generates events. </p> <p>Valid values: replication-instance | replication-server | security-group | replication-task</p>"""
    event_categories: NotRequired[
        "capo_database_migration_service.types.event_categories_list.EventCategoriesList"
    ]
    """<p> A list of event categories from a source type that you've chosen.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EventCategoryGroup:
    out: EventCategoryGroup = {}  # type: ignore[typeddict-item]
    if data.get("SourceType") is not None:
        out["source_type"] = data["SourceType"]
    if data.get("EventCategories") is not None:
        import capo_database_migration_service.types.event_categories_list

        out["event_categories"] = (
            capo_database_migration_service.types.event_categories_list._deserialize_aws_json_1_1(
                data["EventCategories"]
            )
        )
    return out
