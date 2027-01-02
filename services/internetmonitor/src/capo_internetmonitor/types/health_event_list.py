"""Generated from Smithy shape ``com.amazonaws.internetmonitor#HealthEventList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_internetmonitor.types.health_event

HealthEventList: TypeAlias = list["capo_internetmonitor.types.health_event.HealthEvent"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> HealthEventList:
    import capo_internetmonitor.types.health_event

    out: HealthEventList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_internetmonitor.types.health_event._deserialize_json(item))
    return out
