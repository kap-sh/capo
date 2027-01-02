"""Generated from Smithy shape ``com.amazonaws.qapps#User``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qapps.types.user_id


class User(TypedDict, closed=True):
    user_id: NotRequired["capo_qapps.types.user_id.UserId"]
    """<p>The unique identifier of a user.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> User:
    out: User = {}  # type: ignore[typeddict-item]
    if data.get("userId") is not None:
        out["user_id"] = data["userId"]
    return out
