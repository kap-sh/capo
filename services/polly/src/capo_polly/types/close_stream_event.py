"""Generated from Smithy shape ``com.amazonaws.polly#CloseStreamEvent``."""

import json

from typing_extensions import TypedDict

from capo_polly._protocol.eventstream import HeaderValue, Message


class CloseStreamEvent(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def _serialize_json(value: CloseStreamEvent) -> dict:
    out: dict = {}
    return out


def _serialize_event_json(value: CloseStreamEvent) -> bytes:
    headers: dict[str, HeaderValue] = {
        ":message-type": "event",
        ":event-type": "CloseStreamEvent",
        ":content-type": "application/json",
    }
    payload = b""
    payload = json.dumps(_serialize_json(value)).encode("utf-8")
    return Message(headers=headers, payload=payload).encode()
