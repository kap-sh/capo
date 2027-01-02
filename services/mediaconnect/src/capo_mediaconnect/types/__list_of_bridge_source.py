"""Generated from Smithy shape ``com.amazonaws.mediaconnect#__listOfBridgeSource``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.bridge_source

__listOfBridgeSource: TypeAlias = list[
    "capo_mediaconnect.types.bridge_source.BridgeSource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfBridgeSource:
    import capo_mediaconnect.types.bridge_source

    out: __listOfBridgeSource = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconnect.types.bridge_source._deserialize_json(item))
    return out
