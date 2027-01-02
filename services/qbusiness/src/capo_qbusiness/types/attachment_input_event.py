"""Generated from Smithy shape ``com.amazonaws.qbusiness#AttachmentInputEvent``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_qbusiness._protocol.eventstream import HeaderValue, Message

if TYPE_CHECKING:
    import capo_qbusiness.types.attachment_input


class AttachmentInputEvent(TypedDict, closed=True):
    attachment: NotRequired["capo_qbusiness.types.attachment_input.AttachmentInput"]


# --- restJson1 ser/de ---
def _serialize_json(value: AttachmentInputEvent) -> dict:
    out: dict = {}
    if "attachment" in value:
        import capo_qbusiness.types.attachment_input

        out["attachment"] = capo_qbusiness.types.attachment_input._serialize_json(
            value["attachment"]
        )
    return out


def _serialize_event_json(value: AttachmentInputEvent) -> bytes:
    headers: dict[str, HeaderValue] = {
        ":message-type": "event",
        ":event-type": "attachmentEvent",
        ":content-type": "application/json",
    }
    payload = b""
    payload = json.dumps(_serialize_json(value)).encode("utf-8")
    return Message(headers=headers, payload=payload).encode()
