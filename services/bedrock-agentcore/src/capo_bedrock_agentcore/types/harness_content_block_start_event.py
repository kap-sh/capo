"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#HarnessContentBlockStartEvent``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_bedrock_agentcore._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.harness_content_block_start


class HarnessContentBlockStartEvent(TypedDict, closed=True):
    content_block_index: "int"
    """<p>The index of the content block within the message.</p>"""
    start: "capo_bedrock_agentcore.types.harness_content_block_start.HarnessContentBlockStart"
    """<p>The content block start payload.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> HarnessContentBlockStartEvent:
    out: HarnessContentBlockStartEvent = {}  # type: ignore[typeddict-item]
    if data.get("contentBlockIndex") is not None:
        out["content_block_index"] = data["contentBlockIndex"]
    else:
        out["content_block_index"] = 0
    if data.get("start") is not None:
        import capo_bedrock_agentcore.types.harness_content_block_start

        out["start"] = (
            capo_bedrock_agentcore.types.harness_content_block_start._deserialize_json(
                data["start"]
            )
        )
    else:
        out["start"] = {"$unknown": {"name": ""}}
    return out


def _deserialize_event_json(message: Message) -> HarnessContentBlockStartEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: HarnessContentBlockStartEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
