"""Generated from Smithy shape ``com.amazonaws.sesv2#GetExportJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.job_id


class GetExportJobRequest(TypedDict, closed=True):
    job_id: "capo_sesv2.types.job_id.JobId"
    """<p>The export job ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetExportJobRequest) -> dict:
    out: dict = {}
    return out
