"""Generated from Smithy shape ``com.amazonaws.devopsguru#TagCollectionFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.tag_collection_filter

TagCollectionFilters: TypeAlias = list[
    "capo_devops_guru.types.tag_collection_filter.TagCollectionFilter"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TagCollectionFilters:
    import capo_devops_guru.types.tag_collection_filter

    out: TagCollectionFilters = []
    for item in data:
        if item is None:
            continue
        out.append(capo_devops_guru.types.tag_collection_filter._deserialize_json(item))
    return out
