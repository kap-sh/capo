"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfMotionGraphicsOverlay``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.motion_graphics_overlay

__listOfMotionGraphicsOverlay: TypeAlias = list[
    "capo_medialive.types.motion_graphics_overlay.MotionGraphicsOverlay"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfMotionGraphicsOverlay) -> list:
    import capo_medialive.types.motion_graphics_overlay

    out: list = []
    for item in value:
        out.append(capo_medialive.types.motion_graphics_overlay._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfMotionGraphicsOverlay:
    import capo_medialive.types.motion_graphics_overlay

    out: __listOfMotionGraphicsOverlay = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.motion_graphics_overlay._deserialize_json(item))
    return out
