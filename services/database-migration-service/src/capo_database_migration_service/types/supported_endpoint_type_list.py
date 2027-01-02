"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#SupportedEndpointTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.supported_endpoint_type

SupportedEndpointTypeList: TypeAlias = list[
    "capo_database_migration_service.types.supported_endpoint_type.SupportedEndpointType"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SupportedEndpointTypeList:
    import capo_database_migration_service.types.supported_endpoint_type

    out: SupportedEndpointTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.supported_endpoint_type._deserialize_aws_json_1_1(
                item
            )
        )
    return out
