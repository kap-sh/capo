"""Generated from Smithy shape ``com.amazonaws.finspacedata#EnableUserResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace_data.types.user_id


class EnableUserResponse(TypedDict, closed=True):
    user_id: NotRequired["capo_finspace_data.types.user_id.UserId"]
    """<p>The unique identifier for the active user.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EnableUserResponse:
    out: EnableUserResponse = {}  # type: ignore[typeddict-item]
    if data.get("userId") is not None:
        out["user_id"] = data["userId"]
    return out
