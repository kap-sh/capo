"""Generated from Smithy shape ``com.amazonaws.deadline#CopyJobTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.farm_id
    import capo_deadline.types.job_id
    import capo_deadline.types.queue_id
    import capo_deadline.types.s3_location


class CopyJobTemplateRequest(TypedDict, closed=True):
    farm_id: "capo_deadline.types.farm_id.FarmId"
    """The farm ID to copy."""
    queue_id: "capo_deadline.types.queue_id.QueueId"
    """The queue ID to copy."""
    job_id: "capo_deadline.types.job_id.JobId"
    """The job ID to copy."""
    target_s3_location: "capo_deadline.types.s3_location.S3Location"
    """The Amazon S3 bucket name and key where you would like to add a copy of the job template."""


# --- restJson1 ser/de ---
def _serialize_json(value: CopyJobTemplateRequest) -> dict:
    out: dict = {}
    import capo_deadline.types.s3_location

    out["targetS3Location"] = capo_deadline.types.s3_location._serialize_json(
        value["target_s3_location"]
    )
    return out
