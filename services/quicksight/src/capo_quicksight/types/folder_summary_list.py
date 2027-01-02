"""Generated from Smithy shape ``com.amazonaws.quicksight#FolderSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.folder_summary

FolderSummaryList: TypeAlias = list[
    "capo_quicksight.types.folder_summary.FolderSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FolderSummaryList:
    import capo_quicksight.types.folder_summary

    out: FolderSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.folder_summary._deserialize_json(item))
    return out
