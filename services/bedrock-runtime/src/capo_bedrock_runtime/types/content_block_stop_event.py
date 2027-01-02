"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#ContentBlockStopEvent``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_bedrock_runtime._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.non_negative_integer


class ContentBlockStopEvent(TypedDict, closed=True):
    content_block_index: (
        "capo_bedrock_runtime.types.non_negative_integer.NonNegativeInteger"
    )
    """<p>The index for a content block.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ContentBlockStopEvent:
    out: ContentBlockStopEvent = {}  # type: ignore[typeddict-item]
    if data.get("contentBlockIndex") is not None:
        out["content_block_index"] = data["contentBlockIndex"]
    else:
        out["content_block_index"] = 0
    return out


def _deserialize_event_json(message: Message) -> ContentBlockStopEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: ContentBlockStopEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
