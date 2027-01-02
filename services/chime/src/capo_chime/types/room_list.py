"""Generated from Smithy shape ``com.amazonaws.chime#RoomList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_chime.types.room

RoomList: TypeAlias = list["capo_chime.types.room.Room"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RoomList:
    import capo_chime.types.room

    out: RoomList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_chime.types.room._deserialize_json(item))
    return out


def _redact_sensitive(value: RoomList) -> list[Any]:
    import capo_chime.types.room

    return [capo_chime.types.room._redact_sensitive(item) for item in value]
