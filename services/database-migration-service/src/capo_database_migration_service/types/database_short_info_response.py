"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DatabaseShortInfoResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.string


class DatabaseShortInfoResponse(TypedDict, closed=True):
    database_id: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The ID of a database in a Fleet Advisor collector inventory.</p>"""
    database_name: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The name of a database in a Fleet Advisor collector inventory.</p>"""
    database_ip_address: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The IP address of a database in a Fleet Advisor collector inventory.</p>"""
    database_engine: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The database engine of a database in a Fleet Advisor collector inventory, for example <code>PostgreSQL</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DatabaseShortInfoResponse:
    out: DatabaseShortInfoResponse = {}  # type: ignore[typeddict-item]
    if data.get("DatabaseId") is not None:
        out["database_id"] = data["DatabaseId"]
    if data.get("DatabaseName") is not None:
        out["database_name"] = data["DatabaseName"]
    if data.get("DatabaseIpAddress") is not None:
        out["database_ip_address"] = data["DatabaseIpAddress"]
    if data.get("DatabaseEngine") is not None:
        out["database_engine"] = data["DatabaseEngine"]
    return out
