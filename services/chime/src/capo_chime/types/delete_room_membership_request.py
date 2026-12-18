"""Generated from Smithy shape ``com.amazonaws.chime#DeleteRoomMembershipRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime.types.non_empty_string


class DeleteRoomMembershipRequest(TypedDict, closed=True):
    account_id: "capo_chime.types.non_empty_string.NonEmptyString"
    """<p>The Amazon Chime account ID.</p>"""
    room_id: "capo_chime.types.non_empty_string.NonEmptyString"
    """<p>The room ID.</p>"""
    member_id: "capo_chime.types.non_empty_string.NonEmptyString"
    """<p>The member ID (user ID or bot ID).</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteRoomMembershipRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteRoomMembershipRequest:
    out: DeleteRoomMembershipRequest = {}  # type: ignore[typeddict-item]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    else:
        out["account_id"] = ""
    if data.get("RoomId") is not None:
        out["room_id"] = data["RoomId"]
    else:
        out["room_id"] = ""
    if data.get("MemberId") is not None:
        out["member_id"] = data["MemberId"]
    else:
        out["member_id"] = ""
    return out
