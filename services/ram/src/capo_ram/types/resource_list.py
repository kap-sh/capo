"""Generated from Smithy shape ``com.amazonaws.ram#ResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ram.types.resource

ResourceList: TypeAlias = list["capo_ram.types.resource.Resource"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResourceList:
    import capo_ram.types.resource

    out: ResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ram.types.resource._deserialize_json(item))
    return out
