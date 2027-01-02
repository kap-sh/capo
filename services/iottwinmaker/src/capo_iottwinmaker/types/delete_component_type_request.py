"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#DeleteComponentTypeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.component_type_id
    import capo_iottwinmaker.types.id


class DeleteComponentTypeRequest(TypedDict, closed=True):
    workspace_id: "capo_iottwinmaker.types.id.Id"
    """<p>The ID of the workspace that contains the component type.</p>"""
    component_type_id: "capo_iottwinmaker.types.component_type_id.ComponentTypeId"
    """<p>The ID of the component type to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteComponentTypeRequest) -> dict:
    out: dict = {}
    return out
