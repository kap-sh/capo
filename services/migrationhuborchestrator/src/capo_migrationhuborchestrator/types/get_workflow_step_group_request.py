"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#GetWorkflowStepGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_migrationhuborchestrator.types.migration_workflow_id
    import capo_migrationhuborchestrator.types.step_group_id


class GetWorkflowStepGroupRequest(TypedDict, closed=True):
    id: "capo_migrationhuborchestrator.types.step_group_id.StepGroupId"
    """<p>The ID of the step group.</p>"""
    workflow_id: (
        "capo_migrationhuborchestrator.types.migration_workflow_id.MigrationWorkflowId"
    )
    """<p>The ID of the migration workflow.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetWorkflowStepGroupRequest) -> dict:
    out: dict = {}
    return out
