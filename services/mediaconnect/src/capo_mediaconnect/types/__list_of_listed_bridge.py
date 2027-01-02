"""Generated from Smithy shape ``com.amazonaws.mediaconnect#__listOfListedBridge``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.listed_bridge

__listOfListedBridge: TypeAlias = list[
    "capo_mediaconnect.types.listed_bridge.ListedBridge"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfListedBridge:
    import capo_mediaconnect.types.listed_bridge

    out: __listOfListedBridge = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconnect.types.listed_bridge._deserialize_json(item))
    return out
