"""Generated from Smithy shape ``com.amazonaws.devopsagent#SendMessageContentBlockDeltaEvent``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_devops_agent._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_devops_agent.types.send_message_content_block_delta


class SendMessageContentBlockDeltaEvent(TypedDict, closed=True):
    index: NotRequired["int"]
    """<p>Zero-based index of the content block</p>"""
    delta: NotRequired[
        "capo_devops_agent.types.send_message_content_block_delta.SendMessageContentBlockDelta"
    ]
    """<p>The incremental content delta</p>"""
    sequence_number: NotRequired["int"]
    """<p>Event sequence number</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SendMessageContentBlockDeltaEvent:
    out: SendMessageContentBlockDeltaEvent = {}  # type: ignore[typeddict-item]
    if data.get("index") is not None:
        out["index"] = data["index"]
    if data.get("delta") is not None:
        import capo_devops_agent.types.send_message_content_block_delta

        out["delta"] = (
            capo_devops_agent.types.send_message_content_block_delta._deserialize_json(
                data["delta"]
            )
        )
    if data.get("sequenceNumber") is not None:
        out["sequence_number"] = data["sequenceNumber"]
    return out


def _deserialize_event_json(message: Message) -> SendMessageContentBlockDeltaEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: SendMessageContentBlockDeltaEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
