"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#SchemaResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.database_short_info_response
    import capo_database_migration_service.types.double_optional
    import capo_database_migration_service.types.long_optional
    import capo_database_migration_service.types.schema_short_info_response
    import capo_database_migration_service.types.server_short_info_response
    import capo_database_migration_service.types.string


class SchemaResponse(TypedDict, closed=True):
    code_line_count: NotRequired[
        "capo_database_migration_service.types.long_optional.LongOptional"
    ]
    """<p>The number of lines of code in a schema in a Fleet Advisor collector inventory.</p>"""
    code_size: NotRequired[
        "capo_database_migration_service.types.long_optional.LongOptional"
    ]
    """<p>The size level of the code in a schema in a Fleet Advisor collector inventory.</p>"""
    complexity: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The complexity level of the code in a schema in a Fleet Advisor collector inventory.</p>"""
    server: NotRequired[
        "capo_database_migration_service.types.server_short_info_response.ServerShortInfoResponse"
    ]
    """<p>The database server for a schema in a Fleet Advisor collector inventory.</p>"""
    database_instance: NotRequired[
        "capo_database_migration_service.types.database_short_info_response.DatabaseShortInfoResponse"
    ]
    """<p>The database for a schema in a Fleet Advisor collector inventory.</p>"""
    schema_id: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The ID of a schema in a Fleet Advisor collector inventory.</p>"""
    schema_name: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The name of a schema in a Fleet Advisor collector inventory.</p>"""
    original_schema: NotRequired[
        "capo_database_migration_service.types.schema_short_info_response.SchemaShortInfoResponse"
    ]
    similarity: NotRequired[
        "capo_database_migration_service.types.double_optional.DoubleOptional"
    ]
    """<p>The similarity value for a schema in a Fleet Advisor collector inventory. A higher similarity value indicates that a schema is likely to be a duplicate.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SchemaResponse:
    out: SchemaResponse = {}  # type: ignore[typeddict-item]
    if data.get("CodeLineCount") is not None:
        out["code_line_count"] = data["CodeLineCount"]
    if data.get("CodeSize") is not None:
        out["code_size"] = data["CodeSize"]
    if data.get("Complexity") is not None:
        out["complexity"] = data["Complexity"]
    if data.get("Server") is not None:
        import capo_database_migration_service.types.server_short_info_response

        out["server"] = (
            capo_database_migration_service.types.server_short_info_response._deserialize_aws_json_1_1(
                data["Server"]
            )
        )
    if data.get("DatabaseInstance") is not None:
        import capo_database_migration_service.types.database_short_info_response

        out["database_instance"] = (
            capo_database_migration_service.types.database_short_info_response._deserialize_aws_json_1_1(
                data["DatabaseInstance"]
            )
        )
    if data.get("SchemaId") is not None:
        out["schema_id"] = data["SchemaId"]
    if data.get("SchemaName") is not None:
        out["schema_name"] = data["SchemaName"]
    if data.get("OriginalSchema") is not None:
        import capo_database_migration_service.types.schema_short_info_response

        out["original_schema"] = (
            capo_database_migration_service.types.schema_short_info_response._deserialize_aws_json_1_1(
                data["OriginalSchema"]
            )
        )
    if data.get("Similarity") is not None:
        out["similarity"] = float(data["Similarity"])
    return out
