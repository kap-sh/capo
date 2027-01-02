"""Generated from Smithy shape ``com.amazonaws.drs#DeleteJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_drs.types.job_id


class DeleteJobRequest(TypedDict, closed=True):
    job_id: "capo_drs.types.job_id.JobID"
    """<p>The ID of the Job to be deleted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteJobRequest) -> dict:
    out: dict = {}
    out["jobID"] = value["job_id"]
    return out
