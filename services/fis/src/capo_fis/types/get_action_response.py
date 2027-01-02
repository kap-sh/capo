"""Generated from Smithy shape ``com.amazonaws.fis#GetActionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.action


class GetActionResponse(TypedDict, closed=True):
    action: NotRequired["capo_fis.types.action.Action"]
    """<p>Information about the action.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetActionResponse:
    out: GetActionResponse = {}  # type: ignore[typeddict-item]
    if data.get("action") is not None:
        import capo_fis.types.action

        out["action"] = capo_fis.types.action._deserialize_json(data["action"])
    return out
