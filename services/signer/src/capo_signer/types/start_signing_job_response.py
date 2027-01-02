"""Generated from Smithy shape ``com.amazonaws.signer#StartSigningJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_signer.types.account_id
    import capo_signer.types.job_id


class StartSigningJobResponse(TypedDict, closed=True):
    job_id: NotRequired["capo_signer.types.job_id.JobId"]
    """<p>The ID of your signing job.</p>"""
    job_owner: NotRequired["capo_signer.types.account_id.AccountId"]
    """<p>The AWS account ID of the signing job owner.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartSigningJobResponse:
    out: StartSigningJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("jobId") is not None:
        out["job_id"] = data["jobId"]
    if data.get("jobOwner") is not None:
        out["job_owner"] = data["jobOwner"]
    return out
