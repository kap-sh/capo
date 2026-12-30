"""Generated from Smithy shape ``com.amazonaws.mediaconnect#__listOfSource``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.source

__listOfSource: TypeAlias = list["capo_mediaconnect.types.source.Source"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> __listOfSource:
    import capo_mediaconnect.types.source

    out: __listOfSource = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconnect.types.source.deserialize_json(item))
    return out
