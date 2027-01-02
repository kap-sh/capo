"""Generated from Smithy shape ``com.amazonaws.sesv2#CreateImportJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.job_id


class CreateImportJobResponse(TypedDict, closed=True):
    job_id: NotRequired["capo_sesv2.types.job_id.JobId"]
    """<p>A string that represents the import job ID.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateImportJobResponse:
    out: CreateImportJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("JobId") is not None:
        out["job_id"] = data["JobId"]
    return out
