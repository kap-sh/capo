"""Generated from Smithy shape ``com.amazonaws.batch#SubmitServiceJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.string


class SubmitServiceJobResponse(TypedDict, closed=True):
    job_arn: NotRequired["capo_batch.types.string.String"]
    """<p>The Amazon Resource Name (ARN) for the service job.</p>"""
    job_name: NotRequired["capo_batch.types.string.String"]
    """<p>The name of the service job.</p>"""
    job_id: NotRequired["capo_batch.types.string.String"]
    """<p>The unique identifier for the service job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SubmitServiceJobResponse:
    out: SubmitServiceJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("jobArn") is not None:
        out["job_arn"] = data["jobArn"]
    if data.get("jobName") is not None:
        out["job_name"] = data["jobName"]
    if data.get("jobId") is not None:
        out["job_id"] = data["jobId"]
    return out
