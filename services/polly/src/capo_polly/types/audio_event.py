"""Generated from Smithy shape ``com.amazonaws.polly#AudioEvent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_polly._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_polly.types.audio_chunk


class AudioEvent(TypedDict, closed=True):
    audio_chunk: NotRequired["capo_polly.types.audio_chunk.AudioChunk"]
    """<p>A chunk of synthesized audio data encoded in the format specified by the <code>OutputFormat</code> parameter.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AudioEvent:
    out: AudioEvent = {}  # type: ignore[typeddict-item]
    return out


def _deserialize_event_json(message: Message) -> AudioEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: AudioEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out["audio_chunk"] = payload
    return out
