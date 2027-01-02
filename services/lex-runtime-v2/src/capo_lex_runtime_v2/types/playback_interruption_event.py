"""Generated from Smithy shape ``com.amazonaws.lexruntimev2#PlaybackInterruptionEvent``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_lex_runtime_v2._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_lex_runtime_v2.types.event_id
    import capo_lex_runtime_v2.types.playback_interruption_reason


class PlaybackInterruptionEvent(TypedDict, closed=True):
    event_reason: NotRequired[
        "capo_lex_runtime_v2.types.playback_interruption_reason.PlaybackInterruptionReason"
    ]
    """<p>Indicates the type of user input that Amazon Lex V2 detected.</p>"""
    caused_by_event_id: NotRequired["capo_lex_runtime_v2.types.event_id.EventId"]
    """<p>The identifier of the event that contained the audio, DTMF, or text that caused the interruption.</p>"""
    event_id: NotRequired["capo_lex_runtime_v2.types.event_id.EventId"]
    """<p>A unique identifier of the event sent by Amazon Lex V2. The identifier is in the form <code>RESPONSE-N</code>, where N is a number starting with one and incremented for each event sent by Amazon Lex V2 in the current session.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PlaybackInterruptionEvent:
    out: PlaybackInterruptionEvent = {}  # type: ignore[typeddict-item]
    if data.get("eventReason") is not None:
        import capo_lex_runtime_v2.types.playback_interruption_reason

        out["event_reason"] = (
            capo_lex_runtime_v2.types.playback_interruption_reason._deserialize_json(
                data["eventReason"]
            )
        )
    if data.get("causedByEventId") is not None:
        out["caused_by_event_id"] = data["causedByEventId"]
    if data.get("eventId") is not None:
        out["event_id"] = data["eventId"]
    return out


def _deserialize_event_json(message: Message) -> PlaybackInterruptionEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: PlaybackInterruptionEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
