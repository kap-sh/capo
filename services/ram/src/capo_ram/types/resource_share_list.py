"""Generated from Smithy shape ``com.amazonaws.ram#ResourceShareList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ram.types.resource_share

ResourceShareList: TypeAlias = list["capo_ram.types.resource_share.ResourceShare"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResourceShareList:
    import capo_ram.types.resource_share

    out: ResourceShareList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ram.types.resource_share._deserialize_json(item))
    return out
