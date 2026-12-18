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
def serialize_json(value: DeleteSceneRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteSceneRequest:
    out: DeleteSceneRequest = {}  # type: ignore[typeddict-item]
    if data.get("workspaceId") is not None:
        out["workspace_id"] = data["workspaceId"]
    else:
        out["workspace_id"] = ""
    if data.get("sceneId") is not None:
        out["scene_id"] = data["sceneId"]
    else:
        out["scene_id"] = ""
    return out
