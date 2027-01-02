"""Generated from Smithy shape ``com.amazonaws.connect#WorkspaceSearchConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.workspace_search_criteria

WorkspaceSearchConditionList: TypeAlias = list[
    "capo_connect.types.workspace_search_criteria.WorkspaceSearchCriteria"
]


# --- restJson1 ser/de ---
def _serialize_json(value: WorkspaceSearchConditionList) -> list:
    import capo_connect.types.workspace_search_criteria

    out: list = []
    for item in value:
        out.append(capo_connect.types.workspace_search_criteria._serialize_json(item))
    return out
