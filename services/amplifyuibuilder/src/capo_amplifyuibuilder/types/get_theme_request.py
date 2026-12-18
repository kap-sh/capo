"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#GetThemeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.uuid


class GetThemeRequest(TypedDict, closed=True):
    app_id: "str"
    """<p>The unique ID of the Amplify app.</p>"""
    environment_name: "str"
    """<p>The name of the backend environment that is part of the Amplify app.</p>"""
    id: "capo_amplifyuibuilder.types.uuid.Uuid"
    """<p>The unique ID for the theme.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetThemeRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetThemeRequest:
    out: GetThemeRequest = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("environmentName") is not None:
        out["environment_name"] = data["environmentName"]
    else:
        out["environment_name"] = ""
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    return out
