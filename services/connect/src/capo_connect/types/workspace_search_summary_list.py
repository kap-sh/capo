"""Generated from Smithy shape ``com.amazonaws.connect#WorkspaceSearchSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.workspace_search_summary

WorkspaceSearchSummaryList: TypeAlias = list[
    "capo_connect.types.workspace_search_summary.WorkspaceSearchSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WorkspaceSearchSummaryList:
    import capo_connect.types.workspace_search_summary

    out: WorkspaceSearchSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.workspace_search_summary._deserialize_json(item))
    return out
