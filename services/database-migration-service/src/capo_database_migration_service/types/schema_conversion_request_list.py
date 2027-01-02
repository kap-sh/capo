"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#SchemaConversionRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.schema_conversion_request

SchemaConversionRequestList: TypeAlias = list[
    "capo_database_migration_service.types.schema_conversion_request.SchemaConversionRequest"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SchemaConversionRequestList:
    import capo_database_migration_service.types.schema_conversion_request

    out: SchemaConversionRequestList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.schema_conversion_request._deserialize_aws_json_1_1(
                item
            )
        )
    return out
