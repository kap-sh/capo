"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DeleteFleetAdvisorDatabasesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.string_list


class DeleteFleetAdvisorDatabasesResponse(TypedDict, closed=True):
    database_ids: NotRequired[
        "capo_database_migration_service.types.string_list.StringList"
    ]
    """<p>The IDs of the databases that the operation deleted.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteFleetAdvisorDatabasesResponse:
    out: DeleteFleetAdvisorDatabasesResponse = {}  # type: ignore[typeddict-item]
    if data.get("DatabaseIds") is not None:
        import capo_database_migration_service.types.string_list

        out["database_ids"] = (
            capo_database_migration_service.types.string_list._deserialize_aws_json_1_1(
                data["DatabaseIds"]
            )
        )
    return out
