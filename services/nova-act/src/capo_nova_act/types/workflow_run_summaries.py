"""Generated from Smithy shape ``com.amazonaws.novaact#WorkflowRunSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_nova_act.types.workflow_run_summary

WorkflowRunSummaries: TypeAlias = list[
    "capo_nova_act.types.workflow_run_summary.WorkflowRunSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> WorkflowRunSummaries:
    import capo_nova_act.types.workflow_run_summary

    out: WorkflowRunSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_nova_act.types.workflow_run_summary.deserialize_json(item))
    return out
