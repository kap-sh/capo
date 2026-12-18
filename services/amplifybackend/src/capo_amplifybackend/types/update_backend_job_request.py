"""Generated from Smithy shape ``com.amazonaws.amplifybackend#UpdateBackendJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.__string


class UpdateBackendJobRequest(TypedDict, closed=True):
    app_id: "capo_amplifybackend.types.__string.__string"
    """<p>The app ID.</p>"""
    backend_environment_name: "capo_amplifybackend.types.__string.__string"
    """<p>The name of the backend environment.</p>"""
    job_id: "capo_amplifybackend.types.__string.__string"
    """<p>The ID for the job.</p>"""
    operation: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>Filters the list of response objects to include only those with the specified operation name.</p>"""
    status: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>Filters the list of response objects to include only those with the specified status.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateBackendJobRequest) -> dict:
    out: dict = {}
    if "operation" in value:
        out["operation"] = value["operation"]
    if "status" in value:
        out["status"] = value["status"]
    return out


def deserialize_json(data: dict) -> UpdateBackendJobRequest:
    out: UpdateBackendJobRequest = {}  # type: ignore[typeddict-item]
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
    if data.get("operation") is not None:
        out["operation"] = data["operation"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    return out
