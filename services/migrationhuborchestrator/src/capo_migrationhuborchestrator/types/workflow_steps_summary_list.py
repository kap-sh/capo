"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#WorkflowStepsSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhuborchestrator.types.workflow_step_summary

WorkflowStepsSummaryList: TypeAlias = list[
    "capo_migrationhuborchestrator.types.workflow_step_summary.WorkflowStepSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WorkflowStepsSummaryList:
    import capo_migrationhuborchestrator.types.workflow_step_summary

    out: WorkflowStepsSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migrationhuborchestrator.types.workflow_step_summary._deserialize_json(
                item
            )
        )
    return out
