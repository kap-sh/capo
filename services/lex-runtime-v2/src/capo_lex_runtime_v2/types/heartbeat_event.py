"""Generated from Smithy shape ``com.amazonaws.lexruntimev2#HeartbeatEvent``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_lex_runtime_v2._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_lex_runtime_v2.types.event_id


class HeartbeatEvent(TypedDict, closed=True):
    event_id: NotRequired["capo_lex_runtime_v2.types.event_id.EventId"]
    """<p>A unique identifier of the event sent by Amazon Lex V2. The identifier is in the form <code>RESPONSE-N</code>, where N is a number starting with one and incremented for each event sent by Amazon Lex V2 in the current session.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> HeartbeatEvent:
    out: HeartbeatEvent = {}  # type: ignore[typeddict-item]
    if data.get("eventId") is not None:
        out["event_id"] = data["eventId"]
    return out


def _deserialize_event_json(message: Message) -> HeartbeatEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: HeartbeatEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
