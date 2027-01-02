"""Generated from Smithy shape ``com.amazonaws.migrationhub#MigrationTaskUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migration_hub.types.task
    import capo_migration_hub.types.update_date_time
    import capo_migration_hub.types.update_type


class MigrationTaskUpdate(TypedDict, closed=True):
    update_date_time: NotRequired[
        "capo_migration_hub.types.update_date_time.UpdateDateTime"
    ]
    """<p>The timestamp for the update.</p>"""
    update_type: NotRequired["capo_migration_hub.types.update_type.UpdateType"]
    """<p>The type of the update.</p>"""
    migration_task_state: NotRequired["capo_migration_hub.types.task.Task"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MigrationTaskUpdate:
    out: MigrationTaskUpdate = {}  # type: ignore[typeddict-item]
    if data.get("UpdateDateTime") is not None:
        import capo_migration_hub.types.update_date_time

        out["update_date_time"] = (
            capo_migration_hub.types.update_date_time._deserialize_aws_json_1_1(
                data["UpdateDateTime"]
            )
        )
    if data.get("UpdateType") is not None:
        import capo_migration_hub.types.update_type

        out["update_type"] = (
            capo_migration_hub.types.update_type._deserialize_aws_json_1_1(
                data["UpdateType"]
            )
        )
    if data.get("MigrationTaskState") is not None:
        import capo_migration_hub.types.task

        out["migration_task_state"] = (
            capo_migration_hub.types.task._deserialize_aws_json_1_1(
                data["MigrationTaskState"]
            )
        )
    return out
