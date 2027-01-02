"""Generated from Smithy shape ``com.amazonaws.migrationhub#MigrationTaskSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migration_hub.types.migration_task_summary

MigrationTaskSummaryList: TypeAlias = list[
    "capo_migration_hub.types.migration_task_summary.MigrationTaskSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MigrationTaskSummaryList:
    import capo_migration_hub.types.migration_task_summary

    out: MigrationTaskSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migration_hub.types.migration_task_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
