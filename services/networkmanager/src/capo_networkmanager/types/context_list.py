"""Generated from Smithy shape ``com.amazonaws.networkmanager#ContextList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.context_entry

ContextList: TypeAlias = list["capo_networkmanager.types.context_entry.ContextEntry"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ContextList:
    import capo_networkmanager.types.context_entry

    out: ContextList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_networkmanager.types.context_entry._deserialize_json(item))
    return out
