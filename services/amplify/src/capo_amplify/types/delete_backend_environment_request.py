"""Generated from Smithy shape ``com.amazonaws.amplify#DeleteBackendEnvironmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplify.types.app_id
    import capo_amplify.types.environment_name


class DeleteBackendEnvironmentRequest(TypedDict, closed=True):
    app_id: "capo_amplify.types.app_id.AppId"
    """<p>The unique ID of an Amplify app. </p>"""
    environment_name: "capo_amplify.types.environment_name.EnvironmentName"
    """<p>The name of a backend environment of an Amplify app. </p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteBackendEnvironmentRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteBackendEnvironmentRequest:
    out: DeleteBackendEnvironmentRequest = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("environmentName") is not None:
        out["environment_name"] = data["environmentName"]
    else:
        out["environment_name"] = ""
    return out
