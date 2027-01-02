"""Generated from Smithy shape ``com.amazonaws.glacier#PartList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glacier.types.part_list_element

PartList: TypeAlias = list["capo_glacier.types.part_list_element.PartListElement"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PartList:
    import capo_glacier.types.part_list_element

    out: PartList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glacier.types.part_list_element._deserialize_json(item))
    return out
