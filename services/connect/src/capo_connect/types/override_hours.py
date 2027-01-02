"""Generated from Smithy shape ``com.amazonaws.connect#OverrideHours``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.override_hour

OverrideHours: TypeAlias = list["capo_connect.types.override_hour.OverrideHour"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> OverrideHours:
    import capo_connect.types.override_hour

    out: OverrideHours = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.override_hour._deserialize_json(item))
    return out
