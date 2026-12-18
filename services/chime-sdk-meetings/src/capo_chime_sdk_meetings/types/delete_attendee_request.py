"""Generated from Smithy shape ``com.amazonaws.chimesdkmeetings#DeleteAttendeeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_meetings.types.guid_string


class DeleteAttendeeRequest(TypedDict, closed=True):
    meeting_id: "capo_chime_sdk_meetings.types.guid_string.GuidString"
    """<p>The Amazon Chime SDK meeting ID.</p>"""
    attendee_id: "capo_chime_sdk_meetings.types.guid_string.GuidString"
    """<p>The Amazon Chime SDK attendee ID.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteAttendeeRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteAttendeeRequest:
    out: DeleteAttendeeRequest = {}  # type: ignore[typeddict-item]
    if data.get("MeetingId") is not None:
        out["meeting_id"] = data["MeetingId"]
    else:
        out["meeting_id"] = ""
    if data.get("AttendeeId") is not None:
        out["attendee_id"] = data["AttendeeId"]
    else:
        out["attendee_id"] = ""
    return out
