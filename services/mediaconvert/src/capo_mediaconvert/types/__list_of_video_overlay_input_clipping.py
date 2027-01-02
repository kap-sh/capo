"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfVideoOverlayInputClipping``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.video_overlay_input_clipping

__listOfVideoOverlayInputClipping: TypeAlias = list[
    "capo_mediaconvert.types.video_overlay_input_clipping.VideoOverlayInputClipping"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfVideoOverlayInputClipping) -> list:
    import capo_mediaconvert.types.video_overlay_input_clipping

    out: list = []
    for item in value:
        out.append(
            capo_mediaconvert.types.video_overlay_input_clipping._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> __listOfVideoOverlayInputClipping:
    import capo_mediaconvert.types.video_overlay_input_clipping

    out: __listOfVideoOverlayInputClipping = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediaconvert.types.video_overlay_input_clipping._deserialize_json(item)
        )
    return out
