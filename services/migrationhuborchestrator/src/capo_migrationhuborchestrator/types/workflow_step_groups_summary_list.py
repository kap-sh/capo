"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#WorkflowStepGroupsSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhuborchestrator.types.workflow_step_group_summary

WorkflowStepGroupsSummaryList: TypeAlias = list[
    "capo_migrationhuborchestrator.types.workflow_step_group_summary.WorkflowStepGroupSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WorkflowStepGroupsSummaryList:
    import capo_migrationhuborchestrator.types.workflow_step_group_summary

    out: WorkflowStepGroupsSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migrationhuborchestrator.types.workflow_step_group_summary._deserialize_json(
                item
            )
        )
    return out
