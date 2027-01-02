"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#DestinationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs_realtime.types.destination

DestinationList: TypeAlias = list["capo_ivs_realtime.types.destination.Destination"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DestinationList:
    import capo_ivs_realtime.types.destination

    out: DestinationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ivs_realtime.types.destination._deserialize_json(item))
    return out
