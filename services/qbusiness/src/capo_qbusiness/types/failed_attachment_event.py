"""Generated from Smithy shape ``com.amazonaws.qbusiness#FailedAttachmentEvent``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_qbusiness._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_qbusiness.types.attachment_output
    import capo_qbusiness.types.conversation_id
    import capo_qbusiness.types.message_id


class FailedAttachmentEvent(TypedDict, closed=True):
    conversation_id: NotRequired["capo_qbusiness.types.conversation_id.ConversationId"]
    """<p> The identifier of the conversation associated with the failed file upload.</p>"""
    user_message_id: NotRequired["capo_qbusiness.types.message_id.MessageId"]
    """<p>The identifier of the end user chat message associated with the file upload.</p>"""
    system_message_id: NotRequired["capo_qbusiness.types.message_id.MessageId"]
    """<p>The identifier of the AI-generated message associated with the file upload.</p>"""
    attachment: NotRequired["capo_qbusiness.types.attachment_output.AttachmentOutput"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FailedAttachmentEvent:
    out: FailedAttachmentEvent = {}  # type: ignore[typeddict-item]
    if data.get("conversationId") is not None:
        out["conversation_id"] = data["conversationId"]
    if data.get("userMessageId") is not None:
        out["user_message_id"] = data["userMessageId"]
    if data.get("systemMessageId") is not None:
        out["system_message_id"] = data["systemMessageId"]
    if data.get("attachment") is not None:
        import capo_qbusiness.types.attachment_output

        out["attachment"] = capo_qbusiness.types.attachment_output._deserialize_json(
            data["attachment"]
        )
    return out


def _deserialize_event_json(message: Message) -> FailedAttachmentEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: FailedAttachmentEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
