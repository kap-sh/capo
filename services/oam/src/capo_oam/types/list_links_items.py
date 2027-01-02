"""Generated from Smithy shape ``com.amazonaws.oam#ListLinksItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_oam.types.list_links_item

ListLinksItems: TypeAlias = list["capo_oam.types.list_links_item.ListLinksItem"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListLinksItems:
    import capo_oam.types.list_links_item

    out: ListLinksItems = []
    for item in data:
        if item is None:
            continue
        out.append(capo_oam.types.list_links_item._deserialize_json(item))
    return out
