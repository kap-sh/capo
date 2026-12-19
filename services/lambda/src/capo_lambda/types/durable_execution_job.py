"""Generated from Smithy shape ``com.amazonaws.lambda#DurableExecutionJob``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.boolean
    import capo_lambda.types.durable_execution_job_id
    import capo_lambda.types.durable_execution_job_status
    import capo_lambda.types.durable_execution_job_type
    import capo_lambda.types.job_timestamp
    import capo_lambda.types.numeric_latest_published_or_alias_qualifier


class DurableExecutionJob(TypedDict, closed=True):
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
    qualifier: NotRequired[
        "capo_lambda.types.numeric_latest_published_or_alias_qualifier.NumericLatestPublishedOrAliasQualifier"
    ]
    """<p>The function version that you started the job for. This field isn't present for a job that covers all versions.</p>"""
    dry_run: "capo_lambda.types.boolean.Boolean"
    """<p>Specifies whether the job is a dry run, which counts the matching executions without stopping them.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DurableExecutionJob) -> dict:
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
    if "qualifier" in value:
        out["Qualifier"] = value["qualifier"]
    out["DryRun"] = value.get("dry_run", False)
    return out


def deserialize_json(data: dict) -> DurableExecutionJob:
    out: DurableExecutionJob = {}  # type: ignore[typeddict-item]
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
    if data.get("Qualifier") is not None:
        out["qualifier"] = data["Qualifier"]
    if data.get("DryRun") is not None:
        out["dry_run"] = data["DryRun"]
    else:
        out["dry_run"] = False
    return out
