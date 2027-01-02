"""Generated from Smithy shape ``com.amazonaws.sesv2#CreateExportJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.job_id


class CreateExportJobResponse(TypedDict, closed=True):
    job_id: NotRequired["capo_sesv2.types.job_id.JobId"]
    """<p>A string that represents the export job ID.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateExportJobResponse:
    out: CreateExportJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("JobId") is not None:
        out["job_id"] = data["JobId"]
    return out
