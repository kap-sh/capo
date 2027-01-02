"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#DeleteEntityRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.boolean
    import capo_iottwinmaker.types.entity_id
    import capo_iottwinmaker.types.id


class DeleteEntityRequest(TypedDict, closed=True):
    workspace_id: "capo_iottwinmaker.types.id.Id"
    """<p>The ID of the workspace that contains the entity to delete.</p>"""
    entity_id: "capo_iottwinmaker.types.entity_id.EntityId"
    """<p>The ID of the entity to delete.</p>"""
    is_recursive: NotRequired["capo_iottwinmaker.types.boolean.Boolean"]
    """<p>A Boolean value that specifies whether the operation deletes child entities.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteEntityRequest) -> dict:
    out: dict = {}
    return out
