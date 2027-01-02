"""Generated from Smithy shape ``com.amazonaws.mgn#Cpus``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.cpu

Cpus: TypeAlias = list["capo_mgn.types.cpu.CPU"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Cpus:
    import capo_mgn.types.cpu

    out: Cpus = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mgn.types.cpu._deserialize_json(item))
    return out
