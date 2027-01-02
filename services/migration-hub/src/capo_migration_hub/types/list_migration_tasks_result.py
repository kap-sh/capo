"""Generated from Smithy shape ``com.amazonaws.migrationhub#ListMigrationTasksResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migration_hub.types.migration_task_summary_list
    import capo_migration_hub.types.token


class ListMigrationTasksResult(TypedDict, closed=True):
    next_token: NotRequired["capo_migration_hub.types.token.Token"]
    """<p>If there are more migration tasks than the max result, return the next token to be passed to the next call as a bookmark of where to start from.</p>"""
    migration_task_summary_list: NotRequired[
        "capo_migration_hub.types.migration_task_summary_list.MigrationTaskSummaryList"
    ]
    """<p>Lists the migration task's summary which includes: <code>MigrationTaskName</code>, <code>ProgressPercent</code>, <code>ProgressUpdateStream</code>, <code>Status</code>, and the <code>UpdateDateTime</code> for each task.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListMigrationTasksResult:
    out: ListMigrationTasksResult = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MigrationTaskSummaryList") is not None:
        import capo_migration_hub.types.migration_task_summary_list

        out["migration_task_summary_list"] = (
            capo_migration_hub.types.migration_task_summary_list._deserialize_aws_json_1_1(
                data["MigrationTaskSummaryList"]
            )
        )
    return out
