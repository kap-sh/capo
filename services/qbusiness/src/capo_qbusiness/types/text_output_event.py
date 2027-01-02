"""Generated from Smithy shape ``com.amazonaws.qbusiness#TextOutputEvent``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_qbusiness._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_qbusiness.types.conversation_id
    import capo_qbusiness.types.message_id
    import capo_qbusiness.types.string
    import capo_qbusiness.types.system_message_type


class TextOutputEvent(TypedDict, closed=True):
    system_message_type: NotRequired[
        "capo_qbusiness.types.system_message_type.SystemMessageType"
    ]
    """<p>The type of AI-generated message in a <code>TextOutputEvent</code>. Amazon Q Business currently supports two types of messages:</p> <ul> <li> <p> <code>RESPONSE</code> - The Amazon Q Business system response.</p> </li> <li> <p> <code>GROUNDED_RESPONSE</code> - The corrected, hallucination-reduced, response returned by Amazon Q Business. Available only if hallucination reduction is supported and configured for the application and detected in the end user chat query by Amazon Q Business.</p> </li> </ul>"""
    conversation_id: NotRequired["capo_qbusiness.types.conversation_id.ConversationId"]
    """<p>The identifier of the conversation with which the text output event is associated.</p>"""
    user_message_id: NotRequired["capo_qbusiness.types.message_id.MessageId"]
    """<p>The identifier of an end user message in a <code>TextOutputEvent</code>.</p>"""
    system_message_id: NotRequired["capo_qbusiness.types.message_id.MessageId"]
    """<p>The identifier of an AI-generated message in a <code>TextOutputEvent</code>.</p>"""
    system_message: NotRequired["capo_qbusiness.types.string.String"]
    """<p>An AI-generated message in a <code>TextOutputEvent</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TextOutputEvent:
    out: TextOutputEvent = {}  # type: ignore[typeddict-item]
    if data.get("systemMessageType") is not None:
        import capo_qbusiness.types.system_message_type

        out["system_message_type"] = (
            capo_qbusiness.types.system_message_type._deserialize_json(
                data["systemMessageType"]
            )
        )
    if data.get("conversationId") is not None:
        out["conversation_id"] = data["conversationId"]
    if data.get("userMessageId") is not None:
        out["user_message_id"] = data["userMessageId"]
    if data.get("systemMessageId") is not None:
        out["system_message_id"] = data["systemMessageId"]
    if data.get("systemMessage") is not None:
        out["system_message"] = data["systemMessage"]
    return out


def _deserialize_event_json(message: Message) -> TextOutputEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: TextOutputEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
