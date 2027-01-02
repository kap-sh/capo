"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfMotionGraphicsOverlayActivateSettings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.motion_graphics_overlay_activate_settings

__listOfMotionGraphicsOverlayActivateSettings: TypeAlias = list[
    "capo_medialive.types.motion_graphics_overlay_activate_settings.MotionGraphicsOverlayActivateSettings"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfMotionGraphicsOverlayActivateSettings) -> list:
    import capo_medialive.types.motion_graphics_overlay_activate_settings

    out: list = []
    for item in value:
        out.append(
            capo_medialive.types.motion_graphics_overlay_activate_settings._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> __listOfMotionGraphicsOverlayActivateSettings:
    import capo_medialive.types.motion_graphics_overlay_activate_settings

    out: __listOfMotionGraphicsOverlayActivateSettings = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_medialive.types.motion_graphics_overlay_activate_settings._deserialize_json(
                item
            )
        )
    return out
