"""Generated from Smithy shape ``com.amazonaws.omics#RunGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.run_group_list_item

RunGroupList: TypeAlias = list["capo_omics.types.run_group_list_item.RunGroupListItem"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RunGroupList:
    import capo_omics.types.run_group_list_item

    out: RunGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_omics.types.run_group_list_item._deserialize_json(item))
    return out
