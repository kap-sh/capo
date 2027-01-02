"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfQueue``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.queue

__listOfQueue: TypeAlias = list["capo_mediaconvert.types.queue.Queue"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfQueue:
    import capo_mediaconvert.types.queue

    out: __listOfQueue = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconvert.types.queue._deserialize_json(item))
    return out
