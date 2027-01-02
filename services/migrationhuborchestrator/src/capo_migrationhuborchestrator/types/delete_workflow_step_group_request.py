"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#DeleteWorkflowStepGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_migrationhuborchestrator.types.migration_workflow_id
    import capo_migrationhuborchestrator.types.step_group_id


class DeleteWorkflowStepGroupRequest(TypedDict, closed=True):
    workflow_id: (
        "capo_migrationhuborchestrator.types.migration_workflow_id.MigrationWorkflowId"
    )
    """<p>The ID of the migration workflow.</p>"""
    id: "capo_migrationhuborchestrator.types.step_group_id.StepGroupId"
    """<p>The ID of the step group you want to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteWorkflowStepGroupRequest) -> dict:
    out: dict = {}
    return out
