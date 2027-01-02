"""Generated from Smithy shape ``com.amazonaws.mediaconvert#CreateResourceShareRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__string


class CreateResourceShareRequest(TypedDict, closed=True):
    job_id: NotRequired["capo_mediaconvert.types.__string.__string"]
    """Specify MediaConvert Job ID or ARN to share"""
    support_case_id: NotRequired["capo_mediaconvert.types.__string.__string"]
    """AWS Support case identifier"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateResourceShareRequest) -> dict:
    out: dict = {}
    if "job_id" in value:
        out["jobId"] = value["job_id"]
    if "support_case_id" in value:
        out["supportCaseId"] = value["support_case_id"]
    return out
