"""Generated from Smithy shape ``com.amazonaws.qbusiness#EndOfInputEvent``."""

import json

from typing_extensions import TypedDict

from capo_qbusiness._protocol.eventstream import HeaderValue, Message


class EndOfInputEvent(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def _serialize_json(value: EndOfInputEvent) -> dict:
    out: dict = {}
    return out


def _serialize_event_json(value: EndOfInputEvent) -> bytes:
    headers: dict[str, HeaderValue] = {
        ":message-type": "event",
        ":event-type": "endOfInputEvent",
        ":content-type": "application/json",
    }
    payload = b""
    payload = json.dumps(_serialize_json(value)).encode("utf-8")
    return Message(headers=headers, payload=payload).encode()
