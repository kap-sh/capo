"""Generated from Smithy shape ``com.amazonaws.finspacedata#GetUserRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_finspace_data.types.user_id


class GetUserRequest(TypedDict, closed=True):
    user_id: "capo_finspace_data.types.user_id.UserId"
    """<p>The unique identifier of the user to get data for.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetUserRequest) -> dict:
    out: dict = {}
    return out
