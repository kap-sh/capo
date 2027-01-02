"""Generated from Smithy shape ``com.amazonaws.quicksight#GroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.group

GroupList: TypeAlias = list["capo_quicksight.types.group.Group"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GroupList:
    import capo_quicksight.types.group

    out: GroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.group._deserialize_json(item))
    return out
