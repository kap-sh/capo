"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#EndpointSettingsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.endpoint_setting

EndpointSettingsList: TypeAlias = list[
    "capo_database_migration_service.types.endpoint_setting.EndpointSetting"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EndpointSettingsList:
    import capo_database_migration_service.types.endpoint_setting

    out: EndpointSettingsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.endpoint_setting._deserialize_aws_json_1_1(
                item
            )
        )
    return out
