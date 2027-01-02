"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#EngineVersionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.engine_version

EngineVersionList: TypeAlias = list[
    "capo_database_migration_service.types.engine_version.EngineVersion"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EngineVersionList:
    import capo_database_migration_service.types.engine_version

    out: EngineVersionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.engine_version._deserialize_aws_json_1_1(
                item
            )
        )
    return out
