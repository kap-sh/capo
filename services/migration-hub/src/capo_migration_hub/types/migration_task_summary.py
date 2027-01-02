"""Generated from Smithy shape ``com.amazonaws.migrationhub#MigrationTaskSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migration_hub.types.migration_task_name
    import capo_migration_hub.types.progress_percent
    import capo_migration_hub.types.progress_update_stream
    import capo_migration_hub.types.status
    import capo_migration_hub.types.status_detail
    import capo_migration_hub.types.update_date_time


class MigrationTaskSummary(TypedDict, closed=True):
    progress_update_stream: NotRequired[
        "capo_migration_hub.types.progress_update_stream.ProgressUpdateStream"
    ]
    """<p>An AWS resource used for access control. It should uniquely identify the migration tool as it is used for all updates made by the tool.</p>"""
    migration_task_name: NotRequired[
        "capo_migration_hub.types.migration_task_name.MigrationTaskName"
    ]
    """<p>Unique identifier that references the migration task. <i>Do not store personal data in this field.</i> </p>"""
    status: NotRequired["capo_migration_hub.types.status.Status"]
    """<p>Status of the task.</p>"""
    progress_percent: NotRequired[
        "capo_migration_hub.types.progress_percent.ProgressPercent"
    ]
    """<p>Indication of the percentage completion of the task.</p>"""
    status_detail: NotRequired["capo_migration_hub.types.status_detail.StatusDetail"]
    """<p>Detail information of what is being done within the overall status state.</p>"""
    update_date_time: NotRequired[
        "capo_migration_hub.types.update_date_time.UpdateDateTime"
    ]
    """<p>The timestamp when the task was gathered.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MigrationTaskSummary:
    out: MigrationTaskSummary = {}  # type: ignore[typeddict-item]
    if data.get("ProgressUpdateStream") is not None:
        out["progress_update_stream"] = data["ProgressUpdateStream"]
    if data.get("MigrationTaskName") is not None:
        out["migration_task_name"] = data["MigrationTaskName"]
    if data.get("Status") is not None:
        import capo_migration_hub.types.status

        out["status"] = capo_migration_hub.types.status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("ProgressPercent") is not None:
        out["progress_percent"] = data["ProgressPercent"]
    if data.get("StatusDetail") is not None:
        out["status_detail"] = data["StatusDetail"]
    if data.get("UpdateDateTime") is not None:
        import capo_migration_hub.types.update_date_time

        out["update_date_time"] = (
            capo_migration_hub.types.update_date_time._deserialize_aws_json_1_1(
                data["UpdateDateTime"]
            )
        )
    return out
