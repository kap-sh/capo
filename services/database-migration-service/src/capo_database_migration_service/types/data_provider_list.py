"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DataProviderList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.data_provider

DataProviderList: TypeAlias = list[
    "capo_database_migration_service.types.data_provider.DataProvider"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DataProviderList:
    import capo_database_migration_service.types.data_provider

    out: DataProviderList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.data_provider._deserialize_aws_json_1_1(
                item
            )
        )
    return out
