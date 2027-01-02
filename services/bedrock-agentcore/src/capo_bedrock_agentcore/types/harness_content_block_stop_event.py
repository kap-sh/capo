"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#HarnessContentBlockStopEvent``."""

import json

from typing_extensions import TypedDict

from capo_bedrock_agentcore._protocol.eventstream import Message


class HarnessContentBlockStopEvent(TypedDict, closed=True):
    content_block_index: "int"
    """<p>The index of the content block that ended.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> HarnessContentBlockStopEvent:
    out: HarnessContentBlockStopEvent = {}  # type: ignore[typeddict-item]
    if data.get("contentBlockIndex") is not None:
        out["content_block_index"] = data["contentBlockIndex"]
    else:
        out["content_block_index"] = 0
    return out


def _deserialize_event_json(message: Message) -> HarnessContentBlockStopEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: HarnessContentBlockStopEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
