"""Generated from Smithy shape ``com.amazonaws.glue#ExecutionAttempt``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.description_string
    import capo_glue.types.execution_status
    import capo_glue.types.hash_string
    import capo_glue.types.timestamp


class ExecutionAttempt(TypedDict, closed=True):
    status: NotRequired["capo_glue.types.execution_status.ExecutionStatus"]
    """<p>The status of the last column statistics task run.</p>"""
    column_statistics_task_run_id: NotRequired["capo_glue.types.hash_string.HashString"]
    """<p>A task run ID for the last column statistics task run.</p>"""
    execution_timestamp: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>A timestamp when the last column statistics task run occurred.</p>"""
    error_message: NotRequired["capo_glue.types.description_string.DescriptionString"]
    """<p>An error message associated with the last column statistics task run.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ExecutionAttempt:
    out: ExecutionAttempt = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_glue.types.execution_status

        out["status"] = capo_glue.types.execution_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("ColumnStatisticsTaskRunId") is not None:
        out["column_statistics_task_run_id"] = data["ColumnStatisticsTaskRunId"]
    if data.get("ExecutionTimestamp") is not None:
        import capo_glue.types.timestamp

        out["execution_timestamp"] = (
            capo_glue.types.timestamp._deserialize_aws_json_1_1(
                data["ExecutionTimestamp"]
            )
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out
