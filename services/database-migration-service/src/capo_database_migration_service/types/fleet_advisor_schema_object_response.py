"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#FleetAdvisorSchemaObjectResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.long_optional
    import capo_database_migration_service.types.string


class FleetAdvisorSchemaObjectResponse(TypedDict, closed=True):
    schema_id: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The ID of a schema object in a Fleet Advisor collector inventory.</p>"""
    object_type: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The type of the schema object, as reported by the database engine. Examples include the following:</p> <ul> <li> <p> <code>function</code> </p> </li> <li> <p> <code>trigger</code> </p> </li> <li> <p> <code>SYSTEM_TABLE</code> </p> </li> <li> <p> <code>QUEUE</code> </p> </li> </ul>"""
    number_of_objects: NotRequired[
        "capo_database_migration_service.types.long_optional.LongOptional"
    ]
    """<p>The number of objects in a schema object in a Fleet Advisor collector inventory.</p>"""
    code_line_count: NotRequired[
        "capo_database_migration_service.types.long_optional.LongOptional"
    ]
    """<p>The number of lines of code in a schema object in a Fleet Advisor collector inventory.</p>"""
    code_size: NotRequired[
        "capo_database_migration_service.types.long_optional.LongOptional"
    ]
    """<p>The size level of the code in a schema object in a Fleet Advisor collector inventory.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FleetAdvisorSchemaObjectResponse:
    out: FleetAdvisorSchemaObjectResponse = {}  # type: ignore[typeddict-item]
    if data.get("SchemaId") is not None:
        out["schema_id"] = data["SchemaId"]
    if data.get("ObjectType") is not None:
        out["object_type"] = data["ObjectType"]
    if data.get("NumberOfObjects") is not None:
        out["number_of_objects"] = data["NumberOfObjects"]
    if data.get("CodeLineCount") is not None:
        out["code_line_count"] = data["CodeLineCount"]
    if data.get("CodeSize") is not None:
        out["code_size"] = data["CodeSize"]
    return out
