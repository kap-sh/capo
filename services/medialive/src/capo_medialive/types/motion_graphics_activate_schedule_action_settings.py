"""Generated from Smithy shape ``com.amazonaws.medialive#MotionGraphicsActivateScheduleActionSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_motion_graphics_overlay_activate_settings
    import capo_medialive.types.__long_min0_max86400000
    import capo_medialive.types.__string


class MotionGraphicsActivateScheduleActionSettings(TypedDict, closed=True):
    duration: NotRequired[
        "capo_medialive.types.__long_min0_max86400000.__longMin0Max86400000"
    ]
    """Duration (in milliseconds) that motion graphics should render on to the video stream. Leaving out this property or setting to 0 will result in rendering continuing until a deactivate action is processed."""
    password_param: NotRequired["capo_medialive.types.__string.__string"]
    """Key used to extract the password from EC2 Parameter store"""
    url: NotRequired["capo_medialive.types.__string.__string"]
    """URI of the HTML5 content to be rendered into the live stream."""
    username: NotRequired["capo_medialive.types.__string.__string"]
    """Documentation update needed"""
    overlays: NotRequired[
        "capo_medialive.types.__list_of_motion_graphics_overlay_activate_settings.__listOfMotionGraphicsOverlayActivateSettings"
    ]
    """Content to render into each named motion graphics overlay configured on the channel. Each entry applies only to the overlay it names. The url, username and passwordParam properties of this action apply only to the main motion graphic of the channel. The url property is optional only when this list contains at least one entry."""


# --- restJson1 ser/de ---
def _serialize_json(value: MotionGraphicsActivateScheduleActionSettings) -> dict:
    out: dict = {}
    if "duration" in value:
        out["duration"] = value["duration"]
    if "password_param" in value:
        out["passwordParam"] = value["password_param"]
    if "url" in value:
        out["url"] = value["url"]
    if "username" in value:
        out["username"] = value["username"]
    if "overlays" in value:
        import capo_medialive.types.__list_of_motion_graphics_overlay_activate_settings

        out["overlays"] = (
            capo_medialive.types.__list_of_motion_graphics_overlay_activate_settings._serialize_json(
                value["overlays"]
            )
        )
    return out


def _deserialize_json(data: dict) -> MotionGraphicsActivateScheduleActionSettings:
    out: MotionGraphicsActivateScheduleActionSettings = {}  # type: ignore[typeddict-item]
    if data.get("duration") is not None:
        out["duration"] = data["duration"]
    if data.get("passwordParam") is not None:
        out["password_param"] = data["passwordParam"]
    if data.get("url") is not None:
        out["url"] = data["url"]
    if data.get("username") is not None:
        out["username"] = data["username"]
    if data.get("overlays") is not None:
        import capo_medialive.types.__list_of_motion_graphics_overlay_activate_settings

        out["overlays"] = (
            capo_medialive.types.__list_of_motion_graphics_overlay_activate_settings._deserialize_json(
                data["overlays"]
            )
        )
    return out
