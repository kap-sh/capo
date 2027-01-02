"""Generated from Smithy shape ``com.amazonaws.devopsagent#SendMessageContentBlockStartEvent``."""

import json

from typing_extensions import NotRequired, TypedDict

from capo_devops_agent._protocol.eventstream import Message


class SendMessageContentBlockStartEvent(TypedDict, closed=True):
    index: NotRequired["int"]
    """<p>Zero-based index of the content block</p>"""
    type: NotRequired["str"]
    """<p>The type of content in this block</p>"""
    id: NotRequired["str"]
    """<p>Block identifier</p>"""
    parent_id: NotRequired["str"]
    """<p>Optional parent block ID for nested content blocks (e.g. subagent tool calls)</p>"""
    sequence_number: NotRequired["int"]
    """<p>Event sequence number</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SendMessageContentBlockStartEvent:
    out: SendMessageContentBlockStartEvent = {}  # type: ignore[typeddict-item]
    if data.get("index") is not None:
        out["index"] = data["index"]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("parentId") is not None:
        out["parent_id"] = data["parentId"]
    if data.get("sequenceNumber") is not None:
        out["sequence_number"] = data["sequenceNumber"]
    return out


def _deserialize_event_json(message: Message) -> SendMessageContentBlockStartEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: SendMessageContentBlockStartEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
