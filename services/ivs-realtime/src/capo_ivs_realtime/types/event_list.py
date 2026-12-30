"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#EventList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs_realtime.types.event

EventList: TypeAlias = list["capo_ivs_realtime.types.event.Event"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> EventList:
    import capo_ivs_realtime.types.event

    out: EventList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ivs_realtime.types.event.deserialize_json(item))
    return out
