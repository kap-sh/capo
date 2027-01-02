"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#DeleteMigrationWorkflowRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_migrationhuborchestrator.types.migration_workflow_id


class DeleteMigrationWorkflowRequest(TypedDict, closed=True):
    id: "capo_migrationhuborchestrator.types.migration_workflow_id.MigrationWorkflowId"
    """<p>The ID of the migration workflow you want to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteMigrationWorkflowRequest) -> dict:
    out: dict = {}
    return out
