"""Generated from Smithy shape ``com.amazonaws.chime#RoomMembershipList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_chime.types.room_membership

RoomMembershipList: TypeAlias = list["capo_chime.types.room_membership.RoomMembership"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RoomMembershipList:
    import capo_chime.types.room_membership

    out: RoomMembershipList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_chime.types.room_membership._deserialize_json(item))
    return out


def _redact_sensitive(value: RoomMembershipList) -> list[Any]:
    import capo_chime.types.room_membership

    return [capo_chime.types.room_membership._redact_sensitive(item) for item in value]
