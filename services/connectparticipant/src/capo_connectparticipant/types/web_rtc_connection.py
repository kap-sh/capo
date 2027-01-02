"""Generated from Smithy shape ``com.amazonaws.connectparticipant#WebRTCConnection``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectparticipant.types.attendee
    import capo_connectparticipant.types.web_rtc_meeting


class WebRTCConnection(TypedDict, closed=True):
    attendee: NotRequired["capo_connectparticipant.types.attendee.Attendee"]
    meeting: NotRequired["capo_connectparticipant.types.web_rtc_meeting.WebRTCMeeting"]
    """<p>A meeting created using the Amazon Chime SDK.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WebRTCConnection:
    out: WebRTCConnection = {}  # type: ignore[typeddict-item]
    if data.get("Attendee") is not None:
        import capo_connectparticipant.types.attendee

        out["attendee"] = capo_connectparticipant.types.attendee._deserialize_json(
            data["Attendee"]
        )
    if data.get("Meeting") is not None:
        import capo_connectparticipant.types.web_rtc_meeting

        out["meeting"] = (
            capo_connectparticipant.types.web_rtc_meeting._deserialize_json(
                data["Meeting"]
            )
        )
    return out


def _redact_sensitive(value: WebRTCConnection) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "attendee" in value:
        import capo_connectparticipant.types.attendee

        out["attendee"] = capo_connectparticipant.types.attendee._redact_sensitive(
            value["attendee"]
        )
    return out
