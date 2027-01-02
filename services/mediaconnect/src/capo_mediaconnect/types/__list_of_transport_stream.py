"""Generated from Smithy shape ``com.amazonaws.mediaconnect#__listOfTransportStream``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.transport_stream

__listOfTransportStream: TypeAlias = list[
    "capo_mediaconnect.types.transport_stream.TransportStream"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfTransportStream:
    import capo_mediaconnect.types.transport_stream

    out: __listOfTransportStream = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconnect.types.transport_stream._deserialize_json(item))
    return out
