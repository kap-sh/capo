"""Generated from Smithy shape ``com.amazonaws.ivs#StreamEvents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs.types.stream_event

StreamEvents: TypeAlias = list["capo_ivs.types.stream_event.StreamEvent"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StreamEvents:
    import capo_ivs.types.stream_event

    out: StreamEvents = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ivs.types.stream_event._deserialize_json(item))
    return out
