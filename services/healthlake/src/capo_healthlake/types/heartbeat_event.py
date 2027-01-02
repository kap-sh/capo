"""Generated from Smithy shape ``com.amazonaws.healthlake#HeartbeatEvent``."""

import json

from typing_extensions import TypedDict

from capo_healthlake._protocol.eventstream import Message


class HeartbeatEvent(TypedDict, closed=True):
    pass


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> HeartbeatEvent:
    out: HeartbeatEvent = {}  # type: ignore[typeddict-item]
    return out


def _deserialize_event_aws_json_1_0(message: Message) -> HeartbeatEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: HeartbeatEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_aws_json_1_0(json.loads(payload))
    return out
