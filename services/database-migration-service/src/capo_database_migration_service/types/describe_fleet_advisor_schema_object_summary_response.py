"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DescribeFleetAdvisorSchemaObjectSummaryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.fleet_advisor_schema_object_list
    import capo_database_migration_service.types.string


class DescribeFleetAdvisorSchemaObjectSummaryResponse(TypedDict, closed=True):
    fleet_advisor_schema_objects: NotRequired[
        "capo_database_migration_service.types.fleet_advisor_schema_object_list.FleetAdvisorSchemaObjectList"
    ]
    """<p>A collection of <code>FleetAdvisorSchemaObjectResponse</code> objects.</p>"""
    next_token: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>If <code>NextToken</code> is returned, there are more results available. The value of <code>NextToken</code> is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DescribeFleetAdvisorSchemaObjectSummaryResponse:
    out: DescribeFleetAdvisorSchemaObjectSummaryResponse = {}  # type: ignore[typeddict-item]
    if data.get("FleetAdvisorSchemaObjects") is not None:
        import capo_database_migration_service.types.fleet_advisor_schema_object_list

        out["fleet_advisor_schema_objects"] = (
            capo_database_migration_service.types.fleet_advisor_schema_object_list._deserialize_aws_json_1_1(
                data["FleetAdvisorSchemaObjects"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
