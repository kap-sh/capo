"""Generated from Smithy shape ``com.amazonaws.medialive#MotionGraphicsOverlayActivateSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string
    import capo_medialive.types.__string_min1_max64


class MotionGraphicsOverlayActivateSettings(TypedDict, closed=True):
    name: NotRequired["capo_medialive.types.__string_min1_max64.__stringMin1Max64"]
    """The name of a motion graphics overlay configured in encoderSettings.motionGraphicsConfiguration.motionGraphicsOverlays[].name on the channel."""
    password_param: NotRequired["capo_medialive.types.__string.__string"]
    """Key used to extract the password from EC2 Parameter store"""
    url: NotRequired["capo_medialive.types.__string.__string"]
    """URI of the HTML5 content to be rendered into this overlay."""
    username: NotRequired["capo_medialive.types.__string.__string"]
    """Documentation update needed"""


# --- restJson1 ser/de ---
def _serialize_json(value: MotionGraphicsOverlayActivateSettings) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "password_param" in value:
        out["passwordParam"] = value["password_param"]
    if "url" in value:
        out["url"] = value["url"]
    if "username" in value:
        out["username"] = value["username"]
    return out


def _deserialize_json(data: dict) -> MotionGraphicsOverlayActivateSettings:
    out: MotionGraphicsOverlayActivateSettings = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("passwordParam") is not None:
        out["password_param"] = data["passwordParam"]
    if data.get("url") is not None:
        out["url"] = data["url"]
    if data.get("username") is not None:
        out["username"] = data["username"]
    return out
