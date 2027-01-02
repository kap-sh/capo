"""Generated from Smithy shape ``com.amazonaws.omics#BatchList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.batch_list_item

BatchList: TypeAlias = list["capo_omics.types.batch_list_item.BatchListItem"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchList:
    import capo_omics.types.batch_list_item

    out: BatchList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_omics.types.batch_list_item._deserialize_json(item))
    return out
