"""Generated from Smithy shape ``com.amazonaws.omics#DeleteWorkflowVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_omics.types.workflow_id
    import capo_omics.types.workflow_version_name


class DeleteWorkflowVersionRequest(TypedDict, closed=True):
    workflow_id: "capo_omics.types.workflow_id.WorkflowId"
    """<p>The workflow's ID.</p>"""
    version_name: "capo_omics.types.workflow_version_name.WorkflowVersionName"
    """<p>The workflow version name.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteWorkflowVersionRequest) -> dict:
    out: dict = {}
    return out
