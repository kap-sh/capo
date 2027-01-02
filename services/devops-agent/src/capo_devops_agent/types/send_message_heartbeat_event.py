"""Generated from Smithy shape ``com.amazonaws.devopsagent#SendMessageHeartbeatEvent``."""

import json

from typing_extensions import TypedDict

from capo_devops_agent._protocol.eventstream import Message


class SendMessageHeartbeatEvent(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SendMessageHeartbeatEvent:
    out: SendMessageHeartbeatEvent = {}  # type: ignore[typeddict-item]
    return out


def _deserialize_event_json(message: Message) -> SendMessageHeartbeatEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: SendMessageHeartbeatEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
