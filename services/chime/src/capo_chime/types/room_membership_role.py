"""Generated from Smithy shape ``com.amazonaws.chime#RoomMembershipRole``."""

from typing import Literal, TypeAlias, cast

RoomMembershipRole: TypeAlias = Literal[
    "Administrator",
    "Member",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RoomMembershipRole) -> str:
    return value


def _deserialize_json(data: str) -> RoomMembershipRole:
    return cast(RoomMembershipRole, data)
