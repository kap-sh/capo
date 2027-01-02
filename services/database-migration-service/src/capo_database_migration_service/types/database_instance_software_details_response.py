"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DatabaseInstanceSoftwareDetailsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.integer_optional
    import capo_database_migration_service.types.string


class DatabaseInstanceSoftwareDetailsResponse(TypedDict, closed=True):
    engine: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The database engine of a database in a Fleet Advisor collector inventory, for example <code>Microsoft SQL Server</code>.</p>"""
    engine_version: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The database engine version of a database in a Fleet Advisor collector inventory, for example <code>2019</code>.</p>"""
    engine_edition: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The database engine edition of a database in a Fleet Advisor collector inventory, for example <code>Express</code>.</p>"""
    service_pack: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The service pack level of the database.</p>"""
    support_level: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The support level of the database, for example <code>Mainstream support</code>.</p>"""
    os_architecture: NotRequired[
        "capo_database_migration_service.types.integer_optional.IntegerOptional"
    ]
    """<p>The operating system architecture of the database.</p>"""
    tooltip: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>Information about the database engine software, for example <code>Mainstream support ends on November 14th, 2024</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DatabaseInstanceSoftwareDetailsResponse:
    out: DatabaseInstanceSoftwareDetailsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Engine") is not None:
        out["engine"] = data["Engine"]
    if data.get("EngineVersion") is not None:
        out["engine_version"] = data["EngineVersion"]
    if data.get("EngineEdition") is not None:
        out["engine_edition"] = data["EngineEdition"]
    if data.get("ServicePack") is not None:
        out["service_pack"] = data["ServicePack"]
    if data.get("SupportLevel") is not None:
        out["support_level"] = data["SupportLevel"]
    if data.get("OsArchitecture") is not None:
        out["os_architecture"] = data["OsArchitecture"]
    if data.get("Tooltip") is not None:
        out["tooltip"] = data["Tooltip"]
    return out
