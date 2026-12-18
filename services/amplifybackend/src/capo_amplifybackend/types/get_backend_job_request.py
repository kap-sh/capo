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
def serialize_json(value: GetBackendJobRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetBackendJobRequest:
    out: GetBackendJobRequest = {}  # type: ignore[typeddict-item]
    if data.get("AppId") is not None:
        out["app_id"] = data["AppId"]
    else:
        out["app_id"] = ""
    if data.get("BackendEnvironmentName") is not None:
        out["backend_environment_name"] = data["BackendEnvironmentName"]
    else:
        out["backend_environment_name"] = ""
    if data.get("JobId") is not None:
        out["job_id"] = data["JobId"]
    else:
        out["job_id"] = ""
    return out
