"""Generated from Smithy shape ``com.amazonaws.datazone#SearchInList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.search_in_item

SearchInList: TypeAlias = list["capo_datazone.types.search_in_item.SearchInItem"]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchInList) -> list:
    import capo_datazone.types.search_in_item

    out: list = []
    for item in value:
        out.append(capo_datazone.types.search_in_item._serialize_json(item))
    return out
