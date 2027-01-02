"""Generated from Smithy shape ``com.amazonaws.connect#WorkspaceAssociationSearchSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.workspace_association_search_summary

WorkspaceAssociationSearchSummaryList: TypeAlias = list[
    "capo_connect.types.workspace_association_search_summary.WorkspaceAssociationSearchSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WorkspaceAssociationSearchSummaryList:
    import capo_connect.types.workspace_association_search_summary

    out: WorkspaceAssociationSearchSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.workspace_association_search_summary._deserialize_json(
                item
            )
        )
    return out
