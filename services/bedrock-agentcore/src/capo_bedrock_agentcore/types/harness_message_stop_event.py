"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#HarnessMessageStopEvent``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_bedrock_agentcore._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.harness_stop_reason


class HarnessMessageStopEvent(TypedDict, closed=True):
    stop_reason: "capo_bedrock_agentcore.types.harness_stop_reason.HarnessStopReason"
    """<p>The reason the agent stopped generating.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> HarnessMessageStopEvent:
    out: HarnessMessageStopEvent = {}  # type: ignore[typeddict-item]
    if data.get("stopReason") is not None:
        import capo_bedrock_agentcore.types.harness_stop_reason

        out["stop_reason"] = (
            capo_bedrock_agentcore.types.harness_stop_reason._deserialize_json(
                data["stopReason"]
            )
        )
    else:
        import typing

        out["stop_reason"] = typing.cast(
            "capo_bedrock_agentcore.types.harness_stop_reason.HarnessStopReason", ""
        )
    return out


def _deserialize_event_json(message: Message) -> HarnessMessageStopEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: HarnessMessageStopEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
