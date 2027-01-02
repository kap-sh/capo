"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#WorkspaceSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.workspace_summary

WorkspaceSummaries: TypeAlias = list[
    "capo_iottwinmaker.types.workspace_summary.WorkspaceSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WorkspaceSummaries:
    import capo_iottwinmaker.types.workspace_summary

    out: WorkspaceSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iottwinmaker.types.workspace_summary._deserialize_json(item))
    return out
