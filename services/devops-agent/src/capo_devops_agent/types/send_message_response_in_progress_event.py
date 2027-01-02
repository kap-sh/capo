"""Generated from Smithy shape ``com.amazonaws.devopsagent#SendMessageResponseInProgressEvent``."""

import json

from typing_extensions import NotRequired, TypedDict

from capo_devops_agent._protocol.eventstream import Message


class SendMessageResponseInProgressEvent(TypedDict, closed=True):
    response_id: NotRequired["str"]
    """<p>The response ID</p>"""
    sequence_number: NotRequired["int"]
    """<p>Event sequence number</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SendMessageResponseInProgressEvent:
    out: SendMessageResponseInProgressEvent = {}  # type: ignore[typeddict-item]
    if data.get("responseId") is not None:
        out["response_id"] = data["responseId"]
    if data.get("sequenceNumber") is not None:
        out["sequence_number"] = data["sequenceNumber"]
    return out


def _deserialize_event_json(message: Message) -> SendMessageResponseInProgressEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: SendMessageResponseInProgressEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
