"""Generated from Smithy shape ``com.amazonaws.amplifybackend#GetBackendJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.__string


class GetBackendJobRequest(TypedDict, closed=True):
    app_id: "capo_amplifybackend.types.__string.__string"
    """<p>The app ID.</p>"""
    backend_environment_name: "capo_amplifybackend.types.__string.__string"
    """<p>The name of the backend environment.</p>"""
    job_id: "capo_amplifybackend.types.__string.__string"
    """<p>The ID for the job.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetBackendJobRequest) -> dict:
    out: dict = {}
    return out
