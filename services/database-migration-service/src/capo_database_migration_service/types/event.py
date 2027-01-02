"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#Event``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.event_categories_list
    import capo_database_migration_service.types.source_type
    import capo_database_migration_service.types.string
    import capo_database_migration_service.types.t_stamp


class Event(TypedDict, closed=True):
    source_identifier: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p> The identifier of an event source.</p>"""
    source_type: NotRequired[
        "capo_database_migration_service.types.source_type.SourceType"
    ]
    """<p> The type of DMS resource that generates events. </p> <p>Valid values: replication-instance | endpoint | replication-task</p>"""
    message: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The event message.</p>"""
    event_categories: NotRequired[
        "capo_database_migration_service.types.event_categories_list.EventCategoriesList"
    ]
    """<p>The event categories available for the specified source type.</p>"""
    date: NotRequired["capo_database_migration_service.types.t_stamp.TStamp"]
    """<p>The date of the event.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Event:
    out: Event = {}  # type: ignore[typeddict-item]
    if data.get("SourceIdentifier") is not None:
        out["source_identifier"] = data["SourceIdentifier"]
    if data.get("SourceType") is not None:
        import capo_database_migration_service.types.source_type

        out["source_type"] = (
            capo_database_migration_service.types.source_type._deserialize_aws_json_1_1(
                data["SourceType"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("EventCategories") is not None:
        import capo_database_migration_service.types.event_categories_list

        out["event_categories"] = (
            capo_database_migration_service.types.event_categories_list._deserialize_aws_json_1_1(
                data["EventCategories"]
            )
        )
    if data.get("Date") is not None:
        import capo_database_migration_service.types.t_stamp

        out["date"] = (
            capo_database_migration_service.types.t_stamp._deserialize_aws_json_1_1(
                data["Date"]
            )
        )
    return out
