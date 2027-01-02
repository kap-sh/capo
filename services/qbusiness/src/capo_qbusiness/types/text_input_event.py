"""Generated from Smithy shape ``com.amazonaws.qbusiness#TextInputEvent``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_qbusiness._protocol.eventstream import HeaderValue, Message

if TYPE_CHECKING:
    import capo_qbusiness.types.user_message


class TextInputEvent(TypedDict, closed=True):
    user_message: "capo_qbusiness.types.user_message.UserMessage"
    """<p>A user message in a text message input event.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TextInputEvent) -> dict:
    out: dict = {}
    out["userMessage"] = value["user_message"]
    return out


def _serialize_event_json(value: TextInputEvent) -> bytes:
    headers: dict[str, HeaderValue] = {
        ":message-type": "event",
        ":event-type": "textEvent",
        ":content-type": "application/json",
    }
    payload = b""
    payload = json.dumps(_serialize_json(value)).encode("utf-8")
    return Message(headers=headers, payload=payload).encode()
