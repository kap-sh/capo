"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfVideoOverlayTransition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.video_overlay_transition

__listOfVideoOverlayTransition: TypeAlias = list[
    "capo_mediaconvert.types.video_overlay_transition.VideoOverlayTransition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfVideoOverlayTransition) -> list:
    import capo_mediaconvert.types.video_overlay_transition

    out: list = []
    for item in value:
        out.append(
            capo_mediaconvert.types.video_overlay_transition._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> __listOfVideoOverlayTransition:
    import capo_mediaconvert.types.video_overlay_transition

    out: __listOfVideoOverlayTransition = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediaconvert.types.video_overlay_transition._deserialize_json(item)
        )
    return out
