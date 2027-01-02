"""Generated from Smithy shape ``com.amazonaws.ivschat#RoomList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivschat.types.room_summary

RoomList: TypeAlias = list["capo_ivschat.types.room_summary.RoomSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RoomList:
    import capo_ivschat.types.room_summary

    out: RoomList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ivschat.types.room_summary._deserialize_json(item))
    return out
