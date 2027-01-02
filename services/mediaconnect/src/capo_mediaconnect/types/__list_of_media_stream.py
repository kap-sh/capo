"""Generated from Smithy shape ``com.amazonaws.mediaconnect#__listOfMediaStream``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.media_stream

__listOfMediaStream: TypeAlias = list[
    "capo_mediaconnect.types.media_stream.MediaStream"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfMediaStream:
    import capo_mediaconnect.types.media_stream

    out: __listOfMediaStream = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconnect.types.media_stream._deserialize_json(item))
    return out
