"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ChangeTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.change_type

ChangeTypeList: TypeAlias = list["capo_cleanrooms.types.change_type.ChangeType"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ChangeTypeList:
    import capo_cleanrooms.types.change_type

    out: ChangeTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cleanrooms.types.change_type._deserialize_json(item))
    return out
