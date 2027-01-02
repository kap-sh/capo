"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#ContentBlockStartEvent``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_bedrock_runtime._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.content_block_start
    import capo_bedrock_runtime.types.non_negative_integer


class ContentBlockStartEvent(TypedDict, closed=True):
    start: "capo_bedrock_runtime.types.content_block_start.ContentBlockStart"
    """<p>Start information about a content block start event. </p>"""
    content_block_index: (
        "capo_bedrock_runtime.types.non_negative_integer.NonNegativeInteger"
    )
    """<p>The index for a content block start event.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ContentBlockStartEvent:
    out: ContentBlockStartEvent = {}  # type: ignore[typeddict-item]
    if data.get("start") is not None:
        import capo_bedrock_runtime.types.content_block_start

        out["start"] = capo_bedrock_runtime.types.content_block_start._deserialize_json(
            data["start"]
        )
    else:
        out["start"] = {"$unknown": {"name": ""}}
    if data.get("contentBlockIndex") is not None:
        out["content_block_index"] = data["contentBlockIndex"]
    else:
        out["content_block_index"] = 0
    return out


def _deserialize_event_json(message: Message) -> ContentBlockStartEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: ContentBlockStartEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
