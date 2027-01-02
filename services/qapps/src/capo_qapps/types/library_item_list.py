"""Generated from Smithy shape ``com.amazonaws.qapps#LibraryItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qapps.types.library_item_member

LibraryItemList: TypeAlias = list[
    "capo_qapps.types.library_item_member.LibraryItemMember"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LibraryItemList:
    import capo_qapps.types.library_item_member

    out: LibraryItemList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qapps.types.library_item_member._deserialize_json(item))
    return out
