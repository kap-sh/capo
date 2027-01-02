"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#CreateExportTaskResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.export_task_id


class CreateExportTaskResponse(TypedDict, closed=True):
    task_id: NotRequired["capo_cloudwatch_logs.types.export_task_id.ExportTaskId"]
    """<p>The ID of the export task.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateExportTaskResponse:
    out: CreateExportTaskResponse = {}  # type: ignore[typeddict-item]
    if data.get("taskId") is not None:
        out["task_id"] = data["taskId"]
    return out
