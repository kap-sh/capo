"""Generated from Smithy shape ``com.amazonaws.chime#RedactRoomMessageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime.types.non_empty_string


class RedactRoomMessageRequest(TypedDict, closed=True):
    account_id: "capo_chime.types.non_empty_string.NonEmptyString"
    """<p>The Amazon Chime account ID.</p>"""
    room_id: "capo_chime.types.non_empty_string.NonEmptyString"
    """<p>The room ID.</p>"""
    message_id: "capo_chime.types.non_empty_string.NonEmptyString"
    """<p>The message ID.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: RedactRoomMessageRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> RedactRoomMessageRequest:
    out: RedactRoomMessageRequest = {}  # type: ignore[typeddict-item]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    else:
        out["account_id"] = ""
    if data.get("RoomId") is not None:
        out["room_id"] = data["RoomId"]
    else:
        out["room_id"] = ""
    if data.get("MessageId") is not None:
        out["message_id"] = data["MessageId"]
    else:
        out["message_id"] = ""
    return out
