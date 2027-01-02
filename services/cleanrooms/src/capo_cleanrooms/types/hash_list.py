"""Generated from Smithy shape ``com.amazonaws.cleanrooms#HashList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.hash

HashList: TypeAlias = list["capo_cleanrooms.types.hash.Hash"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> HashList:
    import capo_cleanrooms.types.hash

    out: HashList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cleanrooms.types.hash._deserialize_json(item))
    return out
