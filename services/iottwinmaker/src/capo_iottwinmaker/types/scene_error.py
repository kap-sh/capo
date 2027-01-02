"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#SceneError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.error_message
    import capo_iottwinmaker.types.scene_error_code


class SceneError(TypedDict, closed=True):
    code: NotRequired["capo_iottwinmaker.types.scene_error_code.SceneErrorCode"]
    """<p>The SceneError code.</p>"""
    message: NotRequired["capo_iottwinmaker.types.error_message.ErrorMessage"]
    """<p>The SceneError message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SceneError:
    out: SceneError = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        out["code"] = data["code"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
