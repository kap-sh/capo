"""Generated from Smithy shape ``com.amazonaws.wickr#BasicDeviceObject``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.generic_string


class BasicDeviceObject(TypedDict, closed=True):
    app_id: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The unique application ID for the Wickr app on this device.</p>"""
    created: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The timestamp when the device first appeared in the Wickr database.</p>"""
    last_login: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The timestamp when the device last successfully logged into Wickr. This is also used to determine SSO idle time.</p>"""
    status_text: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The current status of the device, either 'Active' or 'Reset' depending on whether the device is currently active or has been marked for reset.</p>"""
    suspend: NotRequired["bool"]
    """<p>Indicates whether the device is suspended.</p>"""
    type: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The operating system of the device (e.g., 'MacOSX', 'Windows', 'iOS', 'Android').</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BasicDeviceObject:
    out: BasicDeviceObject = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    if data.get("created") is not None:
        out["created"] = data["created"]
    if data.get("lastLogin") is not None:
        out["last_login"] = data["lastLogin"]
    if data.get("statusText") is not None:
        out["status_text"] = data["statusText"]
    if data.get("suspend") is not None:
        out["suspend"] = data["suspend"]
    if data.get("type") is not None:
        out["type"] = data["type"]
    return out
