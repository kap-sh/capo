"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#ContentBlockDeltaEvent``."""

import json
from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_bedrock_runtime._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.content_block_delta
    import capo_bedrock_runtime.types.non_negative_integer


class ContentBlockDeltaEvent(TypedDict, closed=True):
    delta: "capo_bedrock_runtime.types.content_block_delta.ContentBlockDelta"
    """<p>The delta for a content block delta event.</p>"""
    content_block_index: (
        "capo_bedrock_runtime.types.non_negative_integer.NonNegativeInteger"
    )
    """<p>The block index for a content block delta event. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ContentBlockDeltaEvent:
    out: ContentBlockDeltaEvent = {}  # type: ignore[typeddict-item]
    if data.get("delta") is not None:
        import capo_bedrock_runtime.types.content_block_delta

        out["delta"] = capo_bedrock_runtime.types.content_block_delta._deserialize_json(
            data["delta"]
        )
    else:
        out["delta"] = {"$unknown": {"name": ""}}
    if data.get("contentBlockIndex") is not None:
        out["content_block_index"] = data["contentBlockIndex"]
    else:
        out["content_block_index"] = 0
    return out


def _deserialize_event_json(message: Message) -> ContentBlockDeltaEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: ContentBlockDeltaEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out


def _redact_sensitive(value: ContentBlockDeltaEvent) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "delta" in value:
        import capo_bedrock_runtime.types.content_block_delta

        out["delta"] = capo_bedrock_runtime.types.content_block_delta._redact_sensitive(
            value["delta"]
        )
    return out
