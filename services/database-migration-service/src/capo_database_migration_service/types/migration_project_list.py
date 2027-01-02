"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#MigrationProjectList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.migration_project

MigrationProjectList: TypeAlias = list[
    "capo_database_migration_service.types.migration_project.MigrationProject"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MigrationProjectList:
    import capo_database_migration_service.types.migration_project

    out: MigrationProjectList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.migration_project._deserialize_aws_json_1_1(
                item
            )
        )
    return out
