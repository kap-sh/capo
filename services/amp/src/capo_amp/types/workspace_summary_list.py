"""Generated from Smithy shape ``com.amazonaws.amp#WorkspaceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amp.types.workspace_summary

WorkspaceSummaryList: TypeAlias = list[
    "capo_amp.types.workspace_summary.WorkspaceSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> WorkspaceSummaryList:
    import capo_amp.types.workspace_summary

    out: WorkspaceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amp.types.workspace_summary.deserialize_json(item))
    return out
