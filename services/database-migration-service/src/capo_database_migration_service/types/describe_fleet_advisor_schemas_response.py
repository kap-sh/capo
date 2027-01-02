"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DescribeFleetAdvisorSchemasResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.fleet_advisor_schema_list
    import capo_database_migration_service.types.string


class DescribeFleetAdvisorSchemasResponse(TypedDict, closed=True):
    fleet_advisor_schemas: NotRequired[
        "capo_database_migration_service.types.fleet_advisor_schema_list.FleetAdvisorSchemaList"
    ]
    """<p>A collection of <code>SchemaResponse</code> objects.</p>"""
    next_token: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>If <code>NextToken</code> is returned, there are more results available. The value of <code>NextToken</code> is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeFleetAdvisorSchemasResponse:
    out: DescribeFleetAdvisorSchemasResponse = {}  # type: ignore[typeddict-item]
    if data.get("FleetAdvisorSchemas") is not None:
        import capo_database_migration_service.types.fleet_advisor_schema_list

        out["fleet_advisor_schemas"] = (
            capo_database_migration_service.types.fleet_advisor_schema_list._deserialize_aws_json_1_1(
                data["FleetAdvisorSchemas"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
