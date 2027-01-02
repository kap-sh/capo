"""Generated from Smithy shape ``com.amazonaws.connecthealth#MedicalScribeBinaryAudioEvent``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_connecthealth._protocol.eventstream import HeaderValue, Message

if TYPE_CHECKING:
    import capo_connecthealth.types.audio_chunk


class MedicalScribeBinaryAudioEvent(TypedDict, closed=True):
    audio_chunk: "capo_connecthealth.types.audio_chunk.AudioChunk"
    """<p>The raw binary audio data chunk</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MedicalScribeBinaryAudioEvent) -> dict:
    out: dict = {}
    return out


def _serialize_event_json(value: MedicalScribeBinaryAudioEvent) -> bytes:
    headers: dict[str, HeaderValue] = {
        ":message-type": "event",
        ":event-type": "binaryAudioEvent",
        ":content-type": "application/octet-stream",
    }
    payload = b""
    payload = value["audio_chunk"]
    return Message(headers=headers, payload=payload).encode()
