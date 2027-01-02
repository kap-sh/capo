"""Generated from Smithy shape ``com.amazonaws.oam#ListAttachedLinksItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_oam.types.list_attached_links_item

ListAttachedLinksItems: TypeAlias = list[
    "capo_oam.types.list_attached_links_item.ListAttachedLinksItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListAttachedLinksItems:
    import capo_oam.types.list_attached_links_item

    out: ListAttachedLinksItems = []
    for item in data:
        if item is None:
            continue
        out.append(capo_oam.types.list_attached_links_item._deserialize_json(item))
    return out
