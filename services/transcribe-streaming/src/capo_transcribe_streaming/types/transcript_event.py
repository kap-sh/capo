"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#TranscriptEvent``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_transcribe_streaming._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.transcript


class TranscriptEvent(TypedDict, closed=True):
    transcript: NotRequired["capo_transcribe_streaming.types.transcript.Transcript"]
    """<p>Contains <code>Results</code>, which contains a set of transcription results from one or more audio segments, along with additional information per your request parameters. This can include information relating to alternative transcriptions, channel identification, partial result stabilization, language identification, and other transcription-related data.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TranscriptEvent:
    out: TranscriptEvent = {}  # type: ignore[typeddict-item]
    if data.get("Transcript") is not None:
        import capo_transcribe_streaming.types.transcript

        out["transcript"] = (
            capo_transcribe_streaming.types.transcript._deserialize_json(
                data["Transcript"]
            )
        )
    return out


def _deserialize_event_json(message: Message) -> TranscriptEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: TranscriptEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
