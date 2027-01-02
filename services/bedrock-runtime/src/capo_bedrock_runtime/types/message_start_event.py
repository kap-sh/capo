"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#MessageStartEvent``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_bedrock_runtime._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.conversation_role


class MessageStartEvent(TypedDict, closed=True):
    role: "capo_bedrock_runtime.types.conversation_role.ConversationRole"
    """<p>The role for the message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MessageStartEvent:
    out: MessageStartEvent = {}  # type: ignore[typeddict-item]
    if data.get("role") is not None:
        import capo_bedrock_runtime.types.conversation_role

        out["role"] = capo_bedrock_runtime.types.conversation_role._deserialize_json(
            data["role"]
        )
    else:
        import typing

        out["role"] = typing.cast(
            "capo_bedrock_runtime.types.conversation_role.ConversationRole", ""
        )
    return out


def _deserialize_event_json(message: Message) -> MessageStartEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: MessageStartEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
