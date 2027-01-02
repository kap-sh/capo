"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#SchemaShortInfoResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.string


class SchemaShortInfoResponse(TypedDict, closed=True):
    schema_id: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The ID of a schema in a Fleet Advisor collector inventory.</p>"""
    schema_name: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The name of a schema in a Fleet Advisor collector inventory.</p>"""
    database_id: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The ID of a database in a Fleet Advisor collector inventory.</p>"""
    database_name: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The name of a database in a Fleet Advisor collector inventory.</p>"""
    database_ip_address: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The IP address of a database in a Fleet Advisor collector inventory.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SchemaShortInfoResponse:
    out: SchemaShortInfoResponse = {}  # type: ignore[typeddict-item]
    if data.get("SchemaId") is not None:
        out["schema_id"] = data["SchemaId"]
    if data.get("SchemaName") is not None:
        out["schema_name"] = data["SchemaName"]
    if data.get("DatabaseId") is not None:
        out["database_id"] = data["DatabaseId"]
    if data.get("DatabaseName") is not None:
        out["database_name"] = data["DatabaseName"]
    if data.get("DatabaseIpAddress") is not None:
        out["database_ip_address"] = data["DatabaseIpAddress"]
    return out
