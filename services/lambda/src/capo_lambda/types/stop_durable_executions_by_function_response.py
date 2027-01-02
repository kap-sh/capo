"""Generated from Smithy shape ``com.amazonaws.lambda#StopDurableExecutionsByFunctionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.durable_execution_job_id
    import capo_lambda.types.durable_execution_job_status
    import capo_lambda.types.durable_execution_job_type
    import capo_lambda.types.job_timestamp


class StopDurableExecutionsByFunctionResponse(TypedDict, closed=True):
    job_id: "capo_lambda.types.durable_execution_job_id.DurableExecutionJobId"
    """<p>The ID of the job. Use this ID to get or cancel the job.</p>"""
    job_status: (
        "capo_lambda.types.durable_execution_job_status.DurableExecutionJobStatus"
    )
    """<p>The status of the job. A new job has the status <code>IN_PROGRESS</code>.</p>"""
    job_type: "capo_lambda.types.durable_execution_job_type.DurableExecutionJobType"
    """<p>The type of job.</p>"""
    start_timestamp: "capo_lambda.types.job_timestamp.JobTimestamp"
    """<p>The date and time when the job started, in Unix timestamp format.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StopDurableExecutionsByFunctionResponse:
    out: StopDurableExecutionsByFunctionResponse = {}  # type: ignore[typeddict-item]
    if data.get("JobId") is not None:
        out["job_id"] = data["JobId"]
    else:
        out["job_id"] = ""
    if data.get("JobStatus") is not None:
        import capo_lambda.types.durable_execution_job_status

        out["job_status"] = (
            capo_lambda.types.durable_execution_job_status._deserialize_json(
                data["JobStatus"]
            )
        )
    else:
        import typing

        out["job_status"] = typing.cast(
            "capo_lambda.types.durable_execution_job_status.DurableExecutionJobStatus",
            "",
        )
    if data.get("JobType") is not None:
        import capo_lambda.types.durable_execution_job_type

        out["job_type"] = (
            capo_lambda.types.durable_execution_job_type._deserialize_json(
                data["JobType"]
            )
        )
    else:
        import typing

        out["job_type"] = typing.cast(
            "capo_lambda.types.durable_execution_job_type.DurableExecutionJobType", ""
        )
    if data.get("StartTimestamp") is not None:
        import capo_lambda.types.job_timestamp

        out["start_timestamp"] = capo_lambda.types.job_timestamp._deserialize_json(
            data["StartTimestamp"]
        )
    else:
        import datetime

        out["start_timestamp"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out
