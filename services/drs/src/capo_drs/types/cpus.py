"""Generated from Smithy shape ``com.amazonaws.drs#Cpus``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_drs.types.cpu

Cpus: TypeAlias = list["capo_drs.types.cpu.CPU"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Cpus:
    import capo_drs.types.cpu

    out: Cpus = []
    for item in data:
        if item is None:
            continue
        out.append(capo_drs.types.cpu._deserialize_json(item))
    return out
