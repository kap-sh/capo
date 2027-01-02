"""Generated from Smithy shape ``com.amazonaws.chimesdkmeetings#AttendeeIdsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_meetings.types.attendee_id_item

AttendeeIdsList: TypeAlias = list[
    "capo_chime_sdk_meetings.types.attendee_id_item.AttendeeIdItem"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AttendeeIdsList) -> list:
    import capo_chime_sdk_meetings.types.attendee_id_item

    out: list = []
    for item in value:
        out.append(capo_chime_sdk_meetings.types.attendee_id_item._serialize_json(item))
    return out
