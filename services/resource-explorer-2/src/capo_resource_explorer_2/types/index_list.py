"""Generated from Smithy shape ``com.amazonaws.resourceexplorer2#IndexList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resource_explorer_2.types.index

IndexList: TypeAlias = list["capo_resource_explorer_2.types.index.Index"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IndexList:
    import capo_resource_explorer_2.types.index

    out: IndexList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_resource_explorer_2.types.index._deserialize_json(item))
    return out
