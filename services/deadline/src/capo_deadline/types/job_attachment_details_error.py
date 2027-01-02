"""Generated from Smithy shape ``com.amazonaws.deadline#JobAttachmentDetailsError``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.job_entity_error_code
    import capo_deadline.types.job_id
    import capo_deadline.types.string


class JobAttachmentDetailsError(TypedDict, closed=True):
    job_id: "capo_deadline.types.job_id.JobId"
    """The job ID."""
    code: "capo_deadline.types.job_entity_error_code.JobEntityErrorCode"
    """The error code."""
    message: "capo_deadline.types.string.String"
    """The error message detailing the error's cause."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> JobAttachmentDetailsError:
    out: JobAttachmentDetailsError = {}  # type: ignore[typeddict-item]
    if data.get("jobId") is not None:
        out["job_id"] = data["jobId"]
    else:
        out["job_id"] = ""
    if data.get("code") is not None:
        import capo_deadline.types.job_entity_error_code

        out["code"] = capo_deadline.types.job_entity_error_code._deserialize_json(
            data["code"]
        )
    else:
        import typing

        out["code"] = typing.cast(
            "capo_deadline.types.job_entity_error_code.JobEntityErrorCode", ""
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out
