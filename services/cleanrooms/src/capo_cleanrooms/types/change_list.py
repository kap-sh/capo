"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ChangeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.change

ChangeList: TypeAlias = list["capo_cleanrooms.types.change.Change"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ChangeList:
    import capo_cleanrooms.types.change

    out: ChangeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cleanrooms.types.change._deserialize_json(item))
    return out
