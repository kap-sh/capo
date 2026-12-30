"""Generated from Smithy shape ``com.amazonaws.workdocs#PrincipalList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workdocs.types.principal

PrincipalList: TypeAlias = list["capo_workdocs.types.principal.Principal"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> PrincipalList:
    import capo_workdocs.types.principal

    out: PrincipalList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workdocs.types.principal.deserialize_json(item))
    return out
