"""Generated from Smithy shape ``com.amazonaws.oam#ListSinksItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_oam.types.list_sinks_item

ListSinksItems: TypeAlias = list["capo_oam.types.list_sinks_item.ListSinksItem"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListSinksItems:
    import capo_oam.types.list_sinks_item

    out: ListSinksItems = []
    for item in data:
        if item is None:
            continue
        out.append(capo_oam.types.list_sinks_item._deserialize_json(item))
    return out
