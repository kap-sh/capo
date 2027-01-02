"""Generated from Smithy shape ``com.amazonaws.devopsguru#Events``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.event

Events: TypeAlias = list["capo_devops_guru.types.event.Event"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Events:
    import capo_devops_guru.types.event

    out: Events = []
    for item in data:
        if item is None:
            continue
        out.append(capo_devops_guru.types.event._deserialize_json(item))
    return out
