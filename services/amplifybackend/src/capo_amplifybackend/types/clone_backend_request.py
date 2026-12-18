"""Generated from Smithy shape ``com.amazonaws.amplifybackend#CloneBackendRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.__string


class CloneBackendRequest(TypedDict, closed=True):
    app_id: "capo_amplifybackend.types.__string.__string"
    """<p>The app ID.</p>"""
    backend_environment_name: "capo_amplifybackend.types.__string.__string"
    """<p>The name of the backend environment.</p>"""
    target_environment_name: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The name of the destination backend environment to be created.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CloneBackendRequest) -> dict:
    out: dict = {}
    if "target_environment_name" in value:
        out["targetEnvironmentName"] = value["target_environment_name"]
    return out


def deserialize_json(data: dict) -> CloneBackendRequest:
    out: CloneBackendRequest = {}  # type: ignore[typeddict-item]
    if data.get("AppId") is not None:
        out["app_id"] = data["AppId"]
    else:
        out["app_id"] = ""
    if data.get("BackendEnvironmentName") is not None:
        out["backend_environment_name"] = data["BackendEnvironmentName"]
    else:
        out["backend_environment_name"] = ""
    if data.get("targetEnvironmentName") is not None:
        out["target_environment_name"] = data["targetEnvironmentName"]
    return out
