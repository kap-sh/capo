"""Generated from Smithy shape ``com.amazonaws.chime#ListRoomMembershipsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime.types.room_membership_list
    import capo_chime.types.string


class ListRoomMembershipsResponse(TypedDict, closed=True):
    room_memberships: NotRequired[
        "capo_chime.types.room_membership_list.RoomMembershipList"
    ]
    """<p>The room membership details.</p>"""
    next_token: NotRequired["capo_chime.types.string.String"]
    """<p>The token to use to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRoomMembershipsResponse:
    out: ListRoomMembershipsResponse = {}  # type: ignore[typeddict-item]
    if data.get("RoomMemberships") is not None:
        import capo_chime.types.room_membership_list

        out["room_memberships"] = (
            capo_chime.types.room_membership_list._deserialize_json(
                data["RoomMemberships"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def _redact_sensitive(value: ListRoomMembershipsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "room_memberships" in value:
        import capo_chime.types.room_membership_list

        out["room_memberships"] = (
            capo_chime.types.room_membership_list._redact_sensitive(
                value["room_memberships"]
            )
        )
    return out
