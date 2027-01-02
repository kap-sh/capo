"""Generated from Smithy shape ``com.amazonaws.chime#DeleteRoomRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime.types.non_empty_string


class DeleteRoomRequest(TypedDict, closed=True):
    account_id: "capo_chime.types.non_empty_string.NonEmptyString"
    """<p>The Amazon Chime account ID.</p>"""
    room_id: "capo_chime.types.non_empty_string.NonEmptyString"
    """<p>The chat room ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteRoomRequest) -> dict:
    out: dict = {}
    return out
