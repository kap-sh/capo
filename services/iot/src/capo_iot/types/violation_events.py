"""Generated from Smithy shape ``com.amazonaws.iot#ViolationEvents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.violation_event

ViolationEvents: TypeAlias = list["capo_iot.types.violation_event.ViolationEvent"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ViolationEvents:
    import capo_iot.types.violation_event

    out: ViolationEvents = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.violation_event._deserialize_json(item))
    return out
