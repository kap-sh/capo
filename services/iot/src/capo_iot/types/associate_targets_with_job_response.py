"""Generated from Smithy shape ``com.amazonaws.iot#AssociateTargetsWithJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.job_arn
    import capo_iot.types.job_description
    import capo_iot.types.job_id


class AssociateTargetsWithJobResponse(TypedDict, closed=True):
    job_arn: NotRequired["capo_iot.types.job_arn.JobArn"]
    """<p>An ARN identifying the job.</p>"""
    job_id: NotRequired["capo_iot.types.job_id.JobId"]
    """<p>The unique identifier you assigned to this job when it was created.</p>"""
    description: NotRequired["capo_iot.types.job_description.JobDescription"]
    """<p>A short text description of the job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssociateTargetsWithJobResponse:
    out: AssociateTargetsWithJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("jobArn") is not None:
        out["job_arn"] = data["jobArn"]
    if data.get("jobId") is not None:
        out["job_id"] = data["jobId"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    return out
