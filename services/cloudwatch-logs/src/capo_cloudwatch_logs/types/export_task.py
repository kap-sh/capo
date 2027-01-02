"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#ExportTask``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.export_destination_bucket
    import capo_cloudwatch_logs.types.export_destination_prefix
    import capo_cloudwatch_logs.types.export_task_execution_info
    import capo_cloudwatch_logs.types.export_task_id
    import capo_cloudwatch_logs.types.export_task_name
    import capo_cloudwatch_logs.types.export_task_status
    import capo_cloudwatch_logs.types.log_group_name
    import capo_cloudwatch_logs.types.timestamp

ExportTask = TypedDict(
    "ExportTask",
    {
        "task_id": NotRequired[
            "capo_cloudwatch_logs.types.export_task_id.ExportTaskId"
        ],
        "task_name": NotRequired[
            "capo_cloudwatch_logs.types.export_task_name.ExportTaskName"
        ],
        "log_group_name": NotRequired[
            "capo_cloudwatch_logs.types.log_group_name.LogGroupName"
        ],
        "from": NotRequired["capo_cloudwatch_logs.types.timestamp.Timestamp"],
        "to": NotRequired["capo_cloudwatch_logs.types.timestamp.Timestamp"],
        "destination": NotRequired[
            "capo_cloudwatch_logs.types.export_destination_bucket.ExportDestinationBucket"
        ],
        "destination_prefix": NotRequired[
            "capo_cloudwatch_logs.types.export_destination_prefix.ExportDestinationPrefix"
        ],
        "status": NotRequired[
            "capo_cloudwatch_logs.types.export_task_status.ExportTaskStatus"
        ],
        "execution_info": NotRequired[
            "capo_cloudwatch_logs.types.export_task_execution_info.ExportTaskExecutionInfo"
        ],
    },
    closed=True,
)


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ExportTask:
    out: ExportTask = {}  # type: ignore[typeddict-item]
    if data.get("taskId") is not None:
        out["task_id"] = data["taskId"]
    if data.get("taskName") is not None:
        out["task_name"] = data["taskName"]
    if data.get("logGroupName") is not None:
        out["log_group_name"] = data["logGroupName"]
    if data.get("from") is not None:
        out["from"] = data["from"]
    if data.get("to") is not None:
        out["to"] = data["to"]
    if data.get("destination") is not None:
        out["destination"] = data["destination"]
    if data.get("destinationPrefix") is not None:
        out["destination_prefix"] = data["destinationPrefix"]
    if data.get("status") is not None:
        import capo_cloudwatch_logs.types.export_task_status

        out["status"] = (
            capo_cloudwatch_logs.types.export_task_status._deserialize_aws_json_1_1(
                data["status"]
            )
        )
    if data.get("executionInfo") is not None:
        import capo_cloudwatch_logs.types.export_task_execution_info

        out["execution_info"] = (
            capo_cloudwatch_logs.types.export_task_execution_info._deserialize_aws_json_1_1(
                data["executionInfo"]
            )
        )
    return out
