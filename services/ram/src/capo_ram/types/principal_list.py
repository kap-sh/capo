"""Generated from Smithy shape ``com.amazonaws.ram#PrincipalList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ram.types.principal

PrincipalList: TypeAlias = list["capo_ram.types.principal.Principal"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> PrincipalList:
    import capo_ram.types.principal

    out: PrincipalList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ram.types.principal.deserialize_json(item))
    return out
