"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#HarnessMessageStartEvent``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_bedrock_agentcore._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.harness_conversation_role


class HarnessMessageStartEvent(TypedDict, closed=True):
    role: (
        "capo_bedrock_agentcore.types.harness_conversation_role.HarnessConversationRole"
    )
    """<p>The role of the message sender.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> HarnessMessageStartEvent:
    out: HarnessMessageStartEvent = {}  # type: ignore[typeddict-item]
    if data.get("role") is not None:
        import capo_bedrock_agentcore.types.harness_conversation_role

        out["role"] = (
            capo_bedrock_agentcore.types.harness_conversation_role._deserialize_json(
                data["role"]
            )
        )
    else:
        import typing

        out["role"] = typing.cast(
            "capo_bedrock_agentcore.types.harness_conversation_role.HarnessConversationRole",
            "",
        )
    return out


def _deserialize_event_json(message: Message) -> HarnessMessageStartEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: HarnessMessageStartEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
