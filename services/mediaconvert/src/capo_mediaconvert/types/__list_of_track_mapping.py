"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfTrackMapping``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.track_mapping

__listOfTrackMapping: TypeAlias = list[
    "capo_mediaconvert.types.track_mapping.TrackMapping"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfTrackMapping:
    import capo_mediaconvert.types.track_mapping

    out: __listOfTrackMapping = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconvert.types.track_mapping._deserialize_json(item))
    return out
