"""Generated from Smithy shape ``com.amazonaws.amplifybackend#DeleteBackendRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.__string


class DeleteBackendRequest(TypedDict, closed=True):
    app_id: "capo_amplifybackend.types.__string.__string"
    """<p>The app ID.</p>"""
    backend_environment_name: "capo_amplifybackend.types.__string.__string"
    """<p>The name of the backend environment.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteBackendRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteBackendRequest:
    out: DeleteBackendRequest = {}  # type: ignore[typeddict-item]
    if data.get("AppId") is not None:
        out["app_id"] = data["AppId"]
    else:
        out["app_id"] = ""
    if data.get("BackendEnvironmentName") is not None:
        out["backend_environment_name"] = data["BackendEnvironmentName"]
    else:
        out["backend_environment_name"] = ""
    return out
