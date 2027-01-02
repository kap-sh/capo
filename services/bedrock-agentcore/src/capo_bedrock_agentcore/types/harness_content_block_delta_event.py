"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#HarnessContentBlockDeltaEvent``."""

import json
from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_bedrock_agentcore._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.harness_content_block_delta


class HarnessContentBlockDeltaEvent(TypedDict, closed=True):
    content_block_index: "int"
    """<p>The index of the content block being updated.</p>"""
    delta: "capo_bedrock_agentcore.types.harness_content_block_delta.HarnessContentBlockDelta"
    """<p>The delta payload.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> HarnessContentBlockDeltaEvent:
    out: HarnessContentBlockDeltaEvent = {}  # type: ignore[typeddict-item]
    if data.get("contentBlockIndex") is not None:
        out["content_block_index"] = data["contentBlockIndex"]
    else:
        out["content_block_index"] = 0
    if data.get("delta") is not None:
        import capo_bedrock_agentcore.types.harness_content_block_delta

        out["delta"] = (
            capo_bedrock_agentcore.types.harness_content_block_delta._deserialize_json(
                data["delta"]
            )
        )
    else:
        out["delta"] = {"$unknown": {"name": ""}}
    return out


def _deserialize_event_json(message: Message) -> HarnessContentBlockDeltaEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: HarnessContentBlockDeltaEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out


def _redact_sensitive(value: HarnessContentBlockDeltaEvent) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "delta" in value:
        import capo_bedrock_agentcore.types.harness_content_block_delta

        out["delta"] = (
            capo_bedrock_agentcore.types.harness_content_block_delta._redact_sensitive(
                value["delta"]
            )
        )
    return out
