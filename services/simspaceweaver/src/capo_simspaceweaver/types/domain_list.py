"""Generated from Smithy shape ``com.amazonaws.simspaceweaver#DomainList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_simspaceweaver.types.domain

DomainList: TypeAlias = list["capo_simspaceweaver.types.domain.Domain"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DomainList:
    import capo_simspaceweaver.types.domain

    out: DomainList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_simspaceweaver.types.domain._deserialize_json(item))
    return out
