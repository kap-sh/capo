"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DataProviderDescriptorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.data_provider_descriptor

DataProviderDescriptorList: TypeAlias = list[
    "capo_database_migration_service.types.data_provider_descriptor.DataProviderDescriptor"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DataProviderDescriptorList:
    import capo_database_migration_service.types.data_provider_descriptor

    out: DataProviderDescriptorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.data_provider_descriptor._deserialize_aws_json_1_1(
                item
            )
        )
    return out
