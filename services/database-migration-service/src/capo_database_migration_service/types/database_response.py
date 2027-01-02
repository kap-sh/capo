"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DatabaseResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.collectors_list
    import capo_database_migration_service.types.database_instance_software_details_response
    import capo_database_migration_service.types.long_optional
    import capo_database_migration_service.types.server_short_info_response
    import capo_database_migration_service.types.string


class DatabaseResponse(TypedDict, closed=True):
    database_id: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The ID of a database in a Fleet Advisor collector inventory.</p>"""
    database_name: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The name of a database in a Fleet Advisor collector inventory. </p>"""
    ip_address: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The IP address of a database in a Fleet Advisor collector inventory. </p>"""
    number_of_schemas: NotRequired[
        "capo_database_migration_service.types.long_optional.LongOptional"
    ]
    """<p>The number of schemas in a Fleet Advisor collector inventory database. </p>"""
    server: NotRequired[
        "capo_database_migration_service.types.server_short_info_response.ServerShortInfoResponse"
    ]
    """<p>The server name of a database in a Fleet Advisor collector inventory. </p>"""
    software_details: NotRequired[
        "capo_database_migration_service.types.database_instance_software_details_response.DatabaseInstanceSoftwareDetailsResponse"
    ]
    """<p>The software details of a database in a Fleet Advisor collector inventory, such as database engine and version.</p>"""
    collectors: NotRequired[
        "capo_database_migration_service.types.collectors_list.CollectorsList"
    ]
    """<p>A list of collectors associated with the database.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DatabaseResponse:
    out: DatabaseResponse = {}  # type: ignore[typeddict-item]
    if data.get("DatabaseId") is not None:
        out["database_id"] = data["DatabaseId"]
    if data.get("DatabaseName") is not None:
        out["database_name"] = data["DatabaseName"]
    if data.get("IpAddress") is not None:
        out["ip_address"] = data["IpAddress"]
    if data.get("NumberOfSchemas") is not None:
        out["number_of_schemas"] = data["NumberOfSchemas"]
    if data.get("Server") is not None:
        import capo_database_migration_service.types.server_short_info_response

        out["server"] = (
            capo_database_migration_service.types.server_short_info_response._deserialize_aws_json_1_1(
                data["Server"]
            )
        )
    if data.get("SoftwareDetails") is not None:
        import capo_database_migration_service.types.database_instance_software_details_response

        out["software_details"] = (
            capo_database_migration_service.types.database_instance_software_details_response._deserialize_aws_json_1_1(
                data["SoftwareDetails"]
            )
        )
    if data.get("Collectors") is not None:
        import capo_database_migration_service.types.collectors_list

        out["collectors"] = (
            capo_database_migration_service.types.collectors_list._deserialize_aws_json_1_1(
                data["Collectors"]
            )
        )
    return out
