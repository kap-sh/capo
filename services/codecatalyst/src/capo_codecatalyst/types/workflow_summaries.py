"""Generated from Smithy shape ``com.amazonaws.codecatalyst#WorkflowSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecatalyst.types.workflow_summary

WorkflowSummaries: TypeAlias = list[
    "capo_codecatalyst.types.workflow_summary.WorkflowSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WorkflowSummaries:
    import capo_codecatalyst.types.workflow_summary

    out: WorkflowSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codecatalyst.types.workflow_summary._deserialize_json(item))
    return out
