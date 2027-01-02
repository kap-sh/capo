"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#MedicalScribeTranscriptEvent``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_transcribe_streaming._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.medical_scribe_transcript_segment


class MedicalScribeTranscriptEvent(TypedDict, closed=True):
    transcript_segment: NotRequired[
        "capo_transcribe_streaming.types.medical_scribe_transcript_segment.MedicalScribeTranscriptSegment"
    ]
    """<p>The <code>TranscriptSegment</code> associated with a <code>MedicalScribeTranscriptEvent</code>. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MedicalScribeTranscriptEvent:
    out: MedicalScribeTranscriptEvent = {}  # type: ignore[typeddict-item]
    if data.get("TranscriptSegment") is not None:
        import capo_transcribe_streaming.types.medical_scribe_transcript_segment

        out["transcript_segment"] = (
            capo_transcribe_streaming.types.medical_scribe_transcript_segment._deserialize_json(
                data["TranscriptSegment"]
            )
        )
    return out


def _deserialize_event_json(message: Message) -> MedicalScribeTranscriptEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: MedicalScribeTranscriptEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
