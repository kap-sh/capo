"""Generated from Smithy shape ``com.amazonaws.lambda#CancelDurableExecutionJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.durable_execution_job_id
    import capo_lambda.types.durable_execution_job_status
    import capo_lambda.types.durable_execution_job_type


class CancelDurableExecutionJobResponse(TypedDict, closed=True):
    job_id: "capo_lambda.types.durable_execution_job_id.DurableExecutionJobId"
    """<p>The ID of the job.</p>"""
    job_status: (
        "capo_lambda.types.durable_execution_job_status.DurableExecutionJobStatus"
    )
    """<p>The status of the job: <code>CANCELLING</code> or <code>CANCELLED</code>.</p>"""
    job_type: "capo_lambda.types.durable_execution_job_type.DurableExecutionJobType"
    """<p>The type of job.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CancelDurableExecutionJobResponse) -> dict:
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
    return out


def deserialize_json(data: dict) -> CancelDurableExecutionJobResponse:
    out: CancelDurableExecutionJobResponse = {}  # type: ignore[typeddict-item]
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
    return out
