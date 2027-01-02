"""Generated from Smithy shape ``com.amazonaws.chime#CreateMeetingDialOutRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime.types.e164_phone_number
    import capo_chime.types.guid_string
    import capo_chime.types.join_token_string


class CreateMeetingDialOutRequest(TypedDict, closed=True):
    meeting_id: "capo_chime.types.guid_string.GuidString"
    """<p>The Amazon Chime SDK meeting ID.</p>"""
    from_phone_number: "capo_chime.types.e164_phone_number.E164PhoneNumber"
    """<p>Phone number used as the caller ID when the remote party receives a call.</p>"""
    to_phone_number: "capo_chime.types.e164_phone_number.E164PhoneNumber"
    """<p>Phone number called when inviting someone to a meeting.</p>"""
    join_token: "capo_chime.types.join_token_string.JoinTokenString"
    """<p>Token used by the Amazon Chime SDK attendee. Call the <a href="https://docs.aws.amazon.com/chime/latest/APIReference/API_CreateAttendee.html">CreateAttendee</a> action to get a join token.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateMeetingDialOutRequest) -> dict:
    out: dict = {}
    out["FromPhoneNumber"] = value["from_phone_number"]
    out["ToPhoneNumber"] = value["to_phone_number"]
    out["JoinToken"] = value["join_token"]
    return out


def _redact_sensitive(value: CreateMeetingDialOutRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "from_phone_number" in value:
        out["from_phone_number"] = "*** Sensitive Data Redacted ***"
    if "to_phone_number" in value:
        out["to_phone_number"] = "*** Sensitive Data Redacted ***"
    if "join_token" in value:
        out["join_token"] = "*** Sensitive Data Redacted ***"
    return out
