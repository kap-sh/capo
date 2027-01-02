"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#RetryWorkflowStepRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_migrationhuborchestrator.types.migration_workflow_id
    import capo_migrationhuborchestrator.types.step_group_id
    import capo_migrationhuborchestrator.types.step_id


class RetryWorkflowStepRequest(TypedDict, closed=True):
    workflow_id: (
        "capo_migrationhuborchestrator.types.migration_workflow_id.MigrationWorkflowId"
    )
    """<p>The ID of the migration workflow.</p>"""
    step_group_id: "capo_migrationhuborchestrator.types.step_group_id.StepGroupId"
    """<p>The ID of the step group.</p>"""
    id: "capo_migrationhuborchestrator.types.step_id.StepId"
    """<p>The ID of the step.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RetryWorkflowStepRequest) -> dict:
    out: dict = {}
    return out
