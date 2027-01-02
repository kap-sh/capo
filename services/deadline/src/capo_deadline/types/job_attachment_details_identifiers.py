"""Generated from Smithy shape ``com.amazonaws.deadline#JobAttachmentDetailsIdentifiers``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.job_id


class JobAttachmentDetailsIdentifiers(TypedDict, closed=True):
    job_id: "capo_deadline.types.job_id.JobId"
    """The job ID."""


# --- restJson1 ser/de ---
def _serialize_json(value: JobAttachmentDetailsIdentifiers) -> dict:
    out: dict = {}
    out["jobId"] = value["job_id"]
    return out
