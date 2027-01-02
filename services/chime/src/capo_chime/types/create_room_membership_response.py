"""Generated from Smithy shape ``com.amazonaws.chime#CreateRoomMembershipResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime.types.room_membership


class CreateRoomMembershipResponse(TypedDict, closed=True):
    room_membership: NotRequired["capo_chime.types.room_membership.RoomMembership"]
    """<p>The room membership details.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateRoomMembershipResponse:
    out: CreateRoomMembershipResponse = {}  # type: ignore[typeddict-item]
    if data.get("RoomMembership") is not None:
        import capo_chime.types.room_membership

        out["room_membership"] = capo_chime.types.room_membership._deserialize_json(
            data["RoomMembership"]
        )
    return out


def _redact_sensitive(value: CreateRoomMembershipResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "room_membership" in value:
        import capo_chime.types.room_membership

        out["room_membership"] = capo_chime.types.room_membership._redact_sensitive(
            value["room_membership"]
        )
    return out
