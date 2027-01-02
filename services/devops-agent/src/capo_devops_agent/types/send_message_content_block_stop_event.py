"""Generated from Smithy shape ``com.amazonaws.devopsagent#SendMessageContentBlockStopEvent``."""

import json

from typing_extensions import NotRequired, TypedDict

from capo_devops_agent._protocol.eventstream import Message


class SendMessageContentBlockStopEvent(TypedDict, closed=True):
    index: NotRequired["int"]
    """<p>Zero-based index of the content block</p>"""
    type: NotRequired["str"]
    """<p>The type of content in this block</p>"""
    text: NotRequired["str"]
    """<p>The accumulated complete content text</p>"""
    last: NotRequired["bool"]
    """<p>Whether this is the final content block in the response</p>"""
    sequence_number: NotRequired["int"]
    """<p>Event sequence number</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SendMessageContentBlockStopEvent:
    out: SendMessageContentBlockStopEvent = {}  # type: ignore[typeddict-item]
    if data.get("index") is not None:
        out["index"] = data["index"]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("text") is not None:
        out["text"] = data["text"]
    if data.get("last") is not None:
        out["last"] = data["last"]
    if data.get("sequenceNumber") is not None:
        out["sequence_number"] = data["sequenceNumber"]
    return out


def _deserialize_event_json(message: Message) -> SendMessageContentBlockStopEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: SendMessageContentBlockStopEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
