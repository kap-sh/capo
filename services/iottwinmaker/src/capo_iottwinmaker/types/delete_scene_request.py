"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#DeleteSceneRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.id


class DeleteSceneRequest(TypedDict, closed=True):
    workspace_id: "capo_iottwinmaker.types.id.Id"
    """<p>The ID of the workspace.</p>"""
    scene_id: "capo_iottwinmaker.types.id.Id"
    """<p>The ID of the scene to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteSceneRequest) -> dict:
    out: dict = {}
    return out
