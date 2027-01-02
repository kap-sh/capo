"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#FleetAdvisorSchemaObjectList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.fleet_advisor_schema_object_response

FleetAdvisorSchemaObjectList: TypeAlias = list[
    "capo_database_migration_service.types.fleet_advisor_schema_object_response.FleetAdvisorSchemaObjectResponse"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FleetAdvisorSchemaObjectList:
    import capo_database_migration_service.types.fleet_advisor_schema_object_response

    out: FleetAdvisorSchemaObjectList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.fleet_advisor_schema_object_response._deserialize_aws_json_1_1(
                item
            )
        )
    return out
