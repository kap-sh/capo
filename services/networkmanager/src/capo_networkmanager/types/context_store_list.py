"""Generated from Smithy shape ``com.amazonaws.networkmanager#ContextStoreList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.context_store

ContextStoreList: TypeAlias = list[
    "capo_networkmanager.types.context_store.ContextStore"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ContextStoreList:
    import capo_networkmanager.types.context_store

    out: ContextStoreList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_networkmanager.types.context_store._deserialize_json(item))
    return out
