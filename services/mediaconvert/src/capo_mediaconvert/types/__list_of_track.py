"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfTrack``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.track

__listOfTrack: TypeAlias = list["capo_mediaconvert.types.track.Track"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> __listOfTrack:
    import capo_mediaconvert.types.track

    out: __listOfTrack = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconvert.types.track.deserialize_json(item))
    return out
