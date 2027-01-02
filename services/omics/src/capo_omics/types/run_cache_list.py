"""Generated from Smithy shape ``com.amazonaws.omics#RunCacheList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.run_cache_list_item

RunCacheList: TypeAlias = list["capo_omics.types.run_cache_list_item.RunCacheListItem"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RunCacheList:
    import capo_omics.types.run_cache_list_item

    out: RunCacheList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_omics.types.run_cache_list_item._deserialize_json(item))
    return out
