"""Generated from Smithy shape ``com.amazonaws.chimesdkmeetings#AttendeeIdItem``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_meetings.types.guid_string


class AttendeeIdItem(TypedDict, closed=True):
    attendee_id: "capo_chime_sdk_meetings.types.guid_string.GuidString"
    """<p>A list of one or more attendee IDs.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AttendeeIdItem) -> dict:
    out: dict = {}
    out["AttendeeId"] = value["attendee_id"]
    return out
