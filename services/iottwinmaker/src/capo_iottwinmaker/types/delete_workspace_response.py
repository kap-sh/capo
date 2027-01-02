"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#DeleteWorkspaceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.workspace_delete_message


class DeleteWorkspaceResponse(TypedDict, closed=True):
    message: NotRequired[
        "capo_iottwinmaker.types.workspace_delete_message.WorkspaceDeleteMessage"
    ]
    """<p>The string that specifies the delete result for the workspace.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteWorkspaceResponse:
    out: DeleteWorkspaceResponse = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
