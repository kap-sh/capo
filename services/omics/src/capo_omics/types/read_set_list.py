"""Generated from Smithy shape ``com.amazonaws.omics#ReadSetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.read_set_list_item

ReadSetList: TypeAlias = list["capo_omics.types.read_set_list_item.ReadSetListItem"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ReadSetList:
    import capo_omics.types.read_set_list_item

    out: ReadSetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_omics.types.read_set_list_item._deserialize_json(item))
    return out
