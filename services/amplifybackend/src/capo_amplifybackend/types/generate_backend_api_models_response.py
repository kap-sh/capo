"""Generated from Smithy shape ``com.amazonaws.amplifybackend#GenerateBackendAPIModelsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.__string


class GenerateBackendAPIModelsResponse(TypedDict, closed=True):
    app_id: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The app ID.</p>"""
    backend_environment_name: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The name of the backend environment.</p>"""
    error: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>If the request fails, this error is returned.</p>"""
    job_id: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The ID for the job.</p>"""
    operation: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The name of the operation.</p>"""
    status: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The current status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GenerateBackendAPIModelsResponse:
    out: GenerateBackendAPIModelsResponse = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    if data.get("backendEnvironmentName") is not None:
        out["backend_environment_name"] = data["backendEnvironmentName"]
    if data.get("error") is not None:
        out["error"] = data["error"]
    if data.get("jobId") is not None:
        out["job_id"] = data["jobId"]
    if data.get("operation") is not None:
        out["operation"] = data["operation"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    return out
