"""Generated from Smithy shape ``com.amazonaws.quicksight#EntityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.entity

EntityList: TypeAlias = list["capo_quicksight.types.entity.Entity"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EntityList:
    import capo_quicksight.types.entity

    out: EntityList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.entity._deserialize_json(item))
    return out
