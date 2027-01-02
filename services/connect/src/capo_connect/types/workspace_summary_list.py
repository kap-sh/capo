"""Generated from Smithy shape ``com.amazonaws.connect#WorkspaceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.workspace_summary

WorkspaceSummaryList: TypeAlias = list[
    "capo_connect.types.workspace_summary.WorkspaceSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WorkspaceSummaryList:
    import capo_connect.types.workspace_summary

    out: WorkspaceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.workspace_summary._deserialize_json(item))
    return out
