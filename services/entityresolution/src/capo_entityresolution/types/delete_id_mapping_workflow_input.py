"""Generated from Smithy shape ``com.amazonaws.entityresolution#DeleteIdMappingWorkflowInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_entityresolution.types.entity_name


class DeleteIdMappingWorkflowInput(TypedDict, closed=True):
    workflow_name: "capo_entityresolution.types.entity_name.EntityName"
    """<p>The name of the workflow to be deleted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteIdMappingWorkflowInput) -> dict:
    out: dict = {}
    return out
