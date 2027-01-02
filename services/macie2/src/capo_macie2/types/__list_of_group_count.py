"""Generated from Smithy shape ``com.amazonaws.macie2#__listOfGroupCount``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.group_count

__listOfGroupCount: TypeAlias = list["capo_macie2.types.group_count.GroupCount"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfGroupCount:
    import capo_macie2.types.group_count

    out: __listOfGroupCount = []
    for item in data:
        if item is None:
            continue
        out.append(capo_macie2.types.group_count._deserialize_json(item))
    return out
