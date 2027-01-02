"""Generated from Smithy shape ``com.amazonaws.codepipeline#PutJobFailureResultInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codepipeline.types.failure_details
    import capo_codepipeline.types.job_id


class PutJobFailureResultInput(TypedDict, closed=True):
    job_id: "capo_codepipeline.types.job_id.JobId"
    """<p>The unique system-generated ID of the job that failed. This is the same ID returned from <code>PollForJobs</code>.</p>"""
    failure_details: "capo_codepipeline.types.failure_details.FailureDetails"
    """<p>The details about the failure of a job.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PutJobFailureResultInput) -> dict:
    out: dict = {}
    out["jobId"] = value["job_id"]
    import capo_codepipeline.types.failure_details

    out["failureDetails"] = (
        capo_codepipeline.types.failure_details._serialize_aws_json_1_1(
            value["failure_details"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PutJobFailureResultInput) -> dict:
    out: dict = {}
    out["jobId"] = value["job_id"]
    import capo_codepipeline.types.failure_details

    out["failureDetails"] = capo_codepipeline.types.failure_details._serialize_cbor(
        value["failure_details"]
    )
    return out
