"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#SourceDataSettings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.source_data_setting

SourceDataSettings: TypeAlias = list[
    "capo_database_migration_service.types.source_data_setting.SourceDataSetting"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SourceDataSettings) -> list:
    import capo_database_migration_service.types.source_data_setting

    out: list = []
    for item in value:
        out.append(
            capo_database_migration_service.types.source_data_setting._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> SourceDataSettings:
    import capo_database_migration_service.types.source_data_setting

    out: SourceDataSettings = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.source_data_setting._deserialize_aws_json_1_1(
                item
            )
        )
    return out
