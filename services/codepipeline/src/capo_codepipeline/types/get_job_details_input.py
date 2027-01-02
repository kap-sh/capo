"""Generated from Smithy shape ``com.amazonaws.codepipeline#GetJobDetailsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codepipeline.types.job_id


class GetJobDetailsInput(TypedDict, closed=True):
    job_id: "capo_codepipeline.types.job_id.JobId"
    """<p>The unique system-generated ID for the job.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetJobDetailsInput) -> dict:
    out: dict = {}
    out["jobId"] = value["job_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetJobDetailsInput) -> dict:
    out: dict = {}
    out["jobId"] = value["job_id"]
    return out
