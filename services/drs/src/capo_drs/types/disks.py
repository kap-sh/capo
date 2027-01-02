"""Generated from Smithy shape ``com.amazonaws.drs#Disks``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_drs.types.disk

Disks: TypeAlias = list["capo_drs.types.disk.Disk"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Disks:
    import capo_drs.types.disk

    out: Disks = []
    for item in data:
        if item is None:
            continue
        out.append(capo_drs.types.disk._deserialize_json(item))
    return out
