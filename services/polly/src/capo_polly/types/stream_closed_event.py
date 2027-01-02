"""Generated from Smithy shape ``com.amazonaws.polly#StreamClosedEvent``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_polly._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_polly.types.request_characters


class StreamClosedEvent(TypedDict, closed=True):
    request_characters: "capo_polly.types.request_characters.RequestCharacters"
    """<p>The total number of characters synthesized during the streaming session.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StreamClosedEvent:
    out: StreamClosedEvent = {}  # type: ignore[typeddict-item]
    if data.get("RequestCharacters") is not None:
        out["request_characters"] = data["RequestCharacters"]
    else:
        out["request_characters"] = 0
    return out


def _deserialize_event_json(message: Message) -> StreamClosedEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: StreamClosedEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
