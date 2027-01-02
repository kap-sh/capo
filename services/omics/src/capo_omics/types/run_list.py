"""Generated from Smithy shape ``com.amazonaws.omics#RunList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.run_list_item

RunList: TypeAlias = list["capo_omics.types.run_list_item.RunListItem"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RunList:
    import capo_omics.types.run_list_item

    out: RunList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_omics.types.run_list_item._deserialize_json(item))
    return out
