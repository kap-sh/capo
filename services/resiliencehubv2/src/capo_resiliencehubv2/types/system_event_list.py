"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#SystemEventList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.system_event

SystemEventList: TypeAlias = list["capo_resiliencehubv2.types.system_event.SystemEvent"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SystemEventList:
    import capo_resiliencehubv2.types.system_event

    out: SystemEventList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_resiliencehubv2.types.system_event._deserialize_json(item))
    return out
