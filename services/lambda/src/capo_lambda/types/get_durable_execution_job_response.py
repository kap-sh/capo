"""Generated from Smithy shape ``com.amazonaws.lambda#GetDurableExecutionJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.durable_execution_job_id
    import capo_lambda.types.durable_execution_job_status
    import capo_lambda.types.durable_execution_job_type
    import capo_lambda.types.failure_reason
    import capo_lambda.types.job_timestamp
    import capo_lambda.types.stop_durable_executions_by_function_details


class GetDurableExecutionJobResponse(TypedDict, closed=True):
    job_id: "capo_lambda.types.durable_execution_job_id.DurableExecutionJobId"
    """<p>The ID of the job.</p>"""
    job_status: (
        "capo_lambda.types.durable_execution_job_status.DurableExecutionJobStatus"
    )
    """<p>The job has one of the following statuses:</p> <ul> <li> <p> <code>IN_PROGRESS</code> – The job is running. A job is active while its status is <code>IN_PROGRESS</code> or <code>CANCELLING</code>.</p> </li> <li> <p> <code>CANCELLING</code> – A <code>CancelDurableExecutionJob</code> request is cancelling the job. The job then changes to <code>CANCELLED</code>, or to <code>COMPLETED</code>, <code>FAILED</code>, or <code>TIMED_OUT</code> if it finishes before Lambda processes the cancellation.</p> </li> <li> <p> <code>CANCELLED</code> – A <code>CancelDurableExecutionJob</code> request cancelled the job.</p> </li> <li> <p> <code>COMPLETED</code> – The job processed every matching execution that it found.</p> </li> <li> <p> <code>FAILED</code> – The job failed. For details, see <code>FailureReason</code> in the <code>GetDurableExecutionJob</code> response.</p> </li> <li> <p> <code>TIMED_OUT</code> – The job didn't finish within 12 hours.</p> </li> </ul>"""
    job_type: "capo_lambda.types.durable_execution_job_type.DurableExecutionJobType"
    """<p>The type of job.</p>"""
    start_timestamp: "capo_lambda.types.job_timestamp.JobTimestamp"
    """<p>The date and time when the job started, in Unix timestamp format.</p>"""
    end_timestamp: NotRequired["capo_lambda.types.job_timestamp.JobTimestamp"]
    """<p>The date and time when the job finished, in Unix timestamp format. This field isn't present until the job reaches a final status.</p>"""
    failure_reason: NotRequired["capo_lambda.types.failure_reason.FailureReason"]
    """<p>The reason that the job failed or timed out. This field is only present when the job status is <code>FAILED</code> or <code>TIMED_OUT</code>. For more information, see <a href="https://docs.aws.amazon.com/lambda/latest/dg/durable-execution-jobs-stop.html#durable-execution-jobs-stop-why-failed">Find out why a job failed</a>.</p>"""
    stop_durable_executions_by_function_details: NotRequired[
        "capo_lambda.types.stop_durable_executions_by_function_details.StopDurableExecutionsByFunctionDetails"
    ]
    """<p>The filters and progress of a <code>StopDurableExecutionsByFunction</code> job.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetDurableExecutionJobResponse) -> dict:
    out: dict = {}
    out["JobId"] = value["job_id"]
    import capo_lambda.types.durable_execution_job_status

    out["JobStatus"] = capo_lambda.types.durable_execution_job_status.serialize_json(
        value["job_status"]
    )
    import capo_lambda.types.durable_execution_job_type

    out["JobType"] = capo_lambda.types.durable_execution_job_type.serialize_json(
        value["job_type"]
    )
    import capo_lambda.types.job_timestamp

    out["StartTimestamp"] = capo_lambda.types.job_timestamp.serialize_json(
        value["start_timestamp"]
    )
    if "end_timestamp" in value:
        import capo_lambda.types.job_timestamp

        out["EndTimestamp"] = capo_lambda.types.job_timestamp.serialize_json(
            value["end_timestamp"]
        )
    if "failure_reason" in value:
        out["FailureReason"] = value["failure_reason"]
    if "stop_durable_executions_by_function_details" in value:
        import capo_lambda.types.stop_durable_executions_by_function_details

        out["StopDurableExecutionsByFunctionDetails"] = (
            capo_lambda.types.stop_durable_executions_by_function_details.serialize_json(
                value["stop_durable_executions_by_function_details"]
            )
        )
    return out


def deserialize_json(data: dict) -> GetDurableExecutionJobResponse:
    out: GetDurableExecutionJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("JobId") is not None:
        out["job_id"] = data["JobId"]
    else:
        out["job_id"] = ""
    if data.get("JobStatus") is not None:
        import capo_lambda.types.durable_execution_job_status

        out["job_status"] = (
            capo_lambda.types.durable_execution_job_status.deserialize_json(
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

        out["job_type"] = capo_lambda.types.durable_execution_job_type.deserialize_json(
            data["JobType"]
        )
    else:
        import typing

        out["job_type"] = typing.cast(
            "capo_lambda.types.durable_execution_job_type.DurableExecutionJobType", ""
        )
    if data.get("StartTimestamp") is not None:
        import capo_lambda.types.job_timestamp

        out["start_timestamp"] = capo_lambda.types.job_timestamp.deserialize_json(
            data["StartTimestamp"]
        )
    else:
        import datetime

        out["start_timestamp"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("EndTimestamp") is not None:
        import capo_lambda.types.job_timestamp

        out["end_timestamp"] = capo_lambda.types.job_timestamp.deserialize_json(
            data["EndTimestamp"]
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("StopDurableExecutionsByFunctionDetails") is not None:
        import capo_lambda.types.stop_durable_executions_by_function_details

        out["stop_durable_executions_by_function_details"] = (
            capo_lambda.types.stop_durable_executions_by_function_details.deserialize_json(
                data["StopDurableExecutionsByFunctionDetails"]
            )
        )
    return out
