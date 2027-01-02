"""Generated from Smithy shape ``com.amazonaws.iotsitewise#Timestamps``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.time_in_nanos

Timestamps: TypeAlias = list["capo_iotsitewise.types.time_in_nanos.TimeInNanos"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Timestamps:
    import capo_iotsitewise.types.time_in_nanos

    out: Timestamps = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.time_in_nanos._deserialize_json(item))
    return out
