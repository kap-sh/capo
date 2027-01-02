"""Generated from Smithy shape ``com.amazonaws.mediaconnect#__listOfTransportStreamProgram``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.transport_stream_program

__listOfTransportStreamProgram: TypeAlias = list[
    "capo_mediaconnect.types.transport_stream_program.TransportStreamProgram"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfTransportStreamProgram:
    import capo_mediaconnect.types.transport_stream_program

    out: __listOfTransportStreamProgram = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediaconnect.types.transport_stream_program._deserialize_json(item)
        )
    return out
