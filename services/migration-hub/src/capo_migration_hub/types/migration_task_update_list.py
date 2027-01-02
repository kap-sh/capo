"""Generated from Smithy shape ``com.amazonaws.migrationhub#MigrationTaskUpdateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migration_hub.types.migration_task_update

MigrationTaskUpdateList: TypeAlias = list[
    "capo_migration_hub.types.migration_task_update.MigrationTaskUpdate"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MigrationTaskUpdateList:
    import capo_migration_hub.types.migration_task_update

    out: MigrationTaskUpdateList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migration_hub.types.migration_task_update._deserialize_aws_json_1_1(
                item
            )
        )
    return out
