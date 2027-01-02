"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#DeleteWorkspaceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.id


class DeleteWorkspaceRequest(TypedDict, closed=True):
    workspace_id: "capo_iottwinmaker.types.id.Id"
    """<p>The ID of the workspace to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteWorkspaceRequest) -> dict:
    out: dict = {}
    return out
