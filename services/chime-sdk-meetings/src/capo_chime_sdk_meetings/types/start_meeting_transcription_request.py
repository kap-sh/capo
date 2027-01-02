"""Generated from Smithy shape ``com.amazonaws.chimesdkmeetings#StartMeetingTranscriptionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_meetings.types.guid_string
    import capo_chime_sdk_meetings.types.transcription_configuration


class StartMeetingTranscriptionRequest(TypedDict, closed=True):
    meeting_id: "capo_chime_sdk_meetings.types.guid_string.GuidString"
    """<p>The unique ID of the meeting being transcribed.</p>"""
    transcription_configuration: "capo_chime_sdk_meetings.types.transcription_configuration.TranscriptionConfiguration"
    """<p>The configuration for the current transcription operation. Must contain <code>EngineTranscribeSettings</code> or <code>EngineTranscribeMedicalSettings</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartMeetingTranscriptionRequest) -> dict:
    out: dict = {}
    import capo_chime_sdk_meetings.types.transcription_configuration

    out["TranscriptionConfiguration"] = (
        capo_chime_sdk_meetings.types.transcription_configuration._serialize_json(
            value["transcription_configuration"]
        )
    )
    return out
