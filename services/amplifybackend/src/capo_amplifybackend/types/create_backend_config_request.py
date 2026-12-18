"""Generated from Smithy shape ``com.amazonaws.amplifybackend#CreateBackendConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.__string


class CreateBackendConfigRequest(TypedDict, closed=True):
    app_id: "capo_amplifybackend.types.__string.__string"
    """<p>The app ID.</p>"""
    backend_manager_app_id: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The app ID for the backend manager.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateBackendConfigRequest) -> dict:
    out: dict = {}
    if "backend_manager_app_id" in value:
        out["backendManagerAppId"] = value["backend_manager_app_id"]
    return out


def deserialize_json(data: dict) -> CreateBackendConfigRequest:
    out: CreateBackendConfigRequest = {}  # type: ignore[typeddict-item]
    if data.get("AppId") is not None:
        out["app_id"] = data["AppId"]
    else:
        out["app_id"] = ""
    if data.get("backendManagerAppId") is not None:
        out["backend_manager_app_id"] = data["backendManagerAppId"]
    return out
