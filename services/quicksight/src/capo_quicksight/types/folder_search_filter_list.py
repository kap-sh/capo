"""Generated from Smithy shape ``com.amazonaws.quicksight#FolderSearchFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.folder_search_filter

FolderSearchFilterList: TypeAlias = list[
    "capo_quicksight.types.folder_search_filter.FolderSearchFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: FolderSearchFilterList) -> list:
    import capo_quicksight.types.folder_search_filter

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.folder_search_filter._serialize_json(item))
    return out
