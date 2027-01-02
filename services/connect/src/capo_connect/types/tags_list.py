"""Generated from Smithy shape ``com.amazonaws.connect#TagsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.tag_set

TagsList: TypeAlias = list["capo_connect.types.tag_set.TagSet"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TagsList:
    import capo_connect.types.tag_set

    out: TagsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.tag_set._deserialize_json(item))
    return out
