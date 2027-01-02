"""Generated from Smithy shape ``com.amazonaws.devopsguru#EventResources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.event_resource

EventResources: TypeAlias = list["capo_devops_guru.types.event_resource.EventResource"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EventResources:
    import capo_devops_guru.types.event_resource

    out: EventResources = []
    for item in data:
        if item is None:
            continue
        out.append(capo_devops_guru.types.event_resource._deserialize_json(item))
    return out
