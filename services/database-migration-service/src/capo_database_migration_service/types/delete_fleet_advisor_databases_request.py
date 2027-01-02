"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DeleteFleetAdvisorDatabasesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.string_list


class DeleteFleetAdvisorDatabasesRequest(TypedDict, closed=True):
    database_ids: "capo_database_migration_service.types.string_list.StringList"
    """<p>The IDs of the Fleet Advisor collector databases to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteFleetAdvisorDatabasesRequest) -> dict:
    out: dict = {}
    import capo_database_migration_service.types.string_list

    out["DatabaseIds"] = (
        capo_database_migration_service.types.string_list._serialize_aws_json_1_1(
            value["database_ids"]
        )
    )
    return out
