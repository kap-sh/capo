"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfVideoOverlay``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.video_overlay

__listOfVideoOverlay: TypeAlias = list[
    "capo_mediaconvert.types.video_overlay.VideoOverlay"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfVideoOverlay) -> list:
    import capo_mediaconvert.types.video_overlay

    out: list = []
    for item in value:
        out.append(capo_mediaconvert.types.video_overlay._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfVideoOverlay:
    import capo_mediaconvert.types.video_overlay

    out: __listOfVideoOverlay = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconvert.types.video_overlay._deserialize_json(item))
    return out
