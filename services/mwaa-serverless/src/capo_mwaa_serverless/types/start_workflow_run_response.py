"""Generated from Smithy shape ``com.amazonaws.mwaaserverless#StartWorkflowRunResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mwaa_serverless.types.id_string
    import capo_mwaa_serverless.types.timestamp_value
    import capo_mwaa_serverless.types.workflow_run_status


class StartWorkflowRunResponse(TypedDict, closed=True):
    run_id: NotRequired["capo_mwaa_serverless.types.id_string.IdString"]
    """<p>The unique identifier of the newly started workflow run.</p>"""
    status: NotRequired[
        "capo_mwaa_serverless.types.workflow_run_status.WorkflowRunStatus"
    ]
    """<p>The initial status of the workflow run. This is typically <code>STARTING</code> when you first create the run.</p>"""
    started_at: NotRequired["capo_mwaa_serverless.types.timestamp_value.TimestampValue"]
    """<p>The timestamp when the workflow run was started, in ISO 8601 date-time format.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> StartWorkflowRunResponse:
    out: StartWorkflowRunResponse = {}  # type: ignore[typeddict-item]
    if data.get("RunId") is not None:
        out["run_id"] = data["RunId"]
    if data.get("Status") is not None:
        import capo_mwaa_serverless.types.workflow_run_status

        out["status"] = (
            capo_mwaa_serverless.types.workflow_run_status._deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    if data.get("StartedAt") is not None:
        import capo_mwaa_serverless.types.timestamp_value

        out["started_at"] = (
            capo_mwaa_serverless.types.timestamp_value._deserialize_aws_json_1_0(
                data["StartedAt"]
            )
        )
    return out
