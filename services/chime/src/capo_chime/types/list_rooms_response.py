"""Generated from Smithy shape ``com.amazonaws.chime#ListRoomsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime.types.room_list
    import capo_chime.types.string


class ListRoomsResponse(TypedDict, closed=True):
    rooms: NotRequired["capo_chime.types.room_list.RoomList"]
    """<p>The room details.</p>"""
    next_token: NotRequired["capo_chime.types.string.String"]
    """<p>The token to use to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRoomsResponse:
    out: ListRoomsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Rooms") is not None:
        import capo_chime.types.room_list

        out["rooms"] = capo_chime.types.room_list._deserialize_json(data["Rooms"])
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def _redact_sensitive(value: ListRoomsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "rooms" in value:
        import capo_chime.types.room_list

        out["rooms"] = capo_chime.types.room_list._redact_sensitive(value["rooms"])
    return out
