"""Generated from Smithy shape ``com.amazonaws.connecthealth#MedicalScribeAudioEvent``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_connecthealth._protocol.eventstream import HeaderValue, Message

if TYPE_CHECKING:
    import capo_connecthealth.types.audio_chunk


class MedicalScribeAudioEvent(TypedDict, closed=True):
    audio_chunk: "capo_connecthealth.types.audio_chunk.AudioChunk"
    """<p>The audio data chunk</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: MedicalScribeAudioEvent) -> dict:
    out: dict = {}
    import capo_connecthealth.types.audio_chunk

    out["audioChunk"] = capo_connecthealth.types.audio_chunk.serialize_json(
        value["audio_chunk"]
    )
    return out


def serialize_event_json(value: MedicalScribeAudioEvent) -> bytes:
    headers: dict[str, HeaderValue] = {
        ":message-type": "event",
        ":event-type": "audioEvent",
        ":content-type": "application/json",
    }
    payload = b""
    payload = json.dumps(serialize_json(value)).encode("utf-8")
    return Message(headers=headers, payload=payload).encode()
