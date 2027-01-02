"""Generated from Smithy shape ``com.amazonaws.entityresolution#GetMatchingWorkflowInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_entityresolution.types.entity_name


class GetMatchingWorkflowInput(TypedDict, closed=True):
    workflow_name: "capo_entityresolution.types.entity_name.EntityName"
    """<p>The name of the workflow.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetMatchingWorkflowInput) -> dict:
    out: dict = {}
    return out
