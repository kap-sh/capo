"""Generated from Smithy shape ``com.amazonaws.timestreamwrite#BatchLoadTask``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_timestream_write.types.batch_load_status
    import capo_timestream_write.types.batch_load_task_id
    import capo_timestream_write.types.date
    import capo_timestream_write.types.resource_name


class BatchLoadTask(TypedDict, closed=True):
    task_id: NotRequired[
        "capo_timestream_write.types.batch_load_task_id.BatchLoadTaskId"
    ]
    """<p>The ID of the batch load task.</p>"""
    task_status: NotRequired[
        "capo_timestream_write.types.batch_load_status.BatchLoadStatus"
    ]
    """<p>Status of the batch load task.</p>"""
    database_name: NotRequired["capo_timestream_write.types.resource_name.ResourceName"]
    """<p>Database name for the database into which a batch load task loads data.</p>"""
    table_name: NotRequired["capo_timestream_write.types.resource_name.ResourceName"]
    """<p>Table name for the table into which a batch load task loads data.</p>"""
    creation_time: NotRequired["capo_timestream_write.types.date.Date"]
    """<p>The time when the Timestream batch load task was created.</p>"""
    last_updated_time: NotRequired["capo_timestream_write.types.date.Date"]
    """<p>The time when the Timestream batch load task was last updated.</p>"""
    resumable_until: NotRequired["capo_timestream_write.types.date.Date"]
    """<p> </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> BatchLoadTask:
    out: BatchLoadTask = {}  # type: ignore[typeddict-item]
    if data.get("TaskId") is not None:
        out["task_id"] = data["TaskId"]
    if data.get("TaskStatus") is not None:
        import capo_timestream_write.types.batch_load_status

        out["task_status"] = (
            capo_timestream_write.types.batch_load_status._deserialize_aws_json_1_0(
                data["TaskStatus"]
            )
        )
    if data.get("DatabaseName") is not None:
        out["database_name"] = data["DatabaseName"]
    if data.get("TableName") is not None:
        out["table_name"] = data["TableName"]
    if data.get("CreationTime") is not None:
        import capo_timestream_write.types.date

        out["creation_time"] = (
            capo_timestream_write.types.date._deserialize_aws_json_1_0(
                data["CreationTime"]
            )
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_timestream_write.types.date

        out["last_updated_time"] = (
            capo_timestream_write.types.date._deserialize_aws_json_1_0(
                data["LastUpdatedTime"]
            )
        )
    if data.get("ResumableUntil") is not None:
        import capo_timestream_write.types.date

        out["resumable_until"] = (
            capo_timestream_write.types.date._deserialize_aws_json_1_0(
                data["ResumableUntil"]
            )
        )
    return out
