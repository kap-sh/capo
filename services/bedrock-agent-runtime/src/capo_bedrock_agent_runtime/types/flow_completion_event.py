"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#FlowCompletionEvent``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_bedrock_agent_runtime._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.flow_completion_reason


class FlowCompletionEvent(TypedDict, closed=True):
    completion_reason: (
        "capo_bedrock_agent_runtime.types.flow_completion_reason.FlowCompletionReason"
    )
    """<p>The reason that the flow completed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FlowCompletionEvent:
    out: FlowCompletionEvent = {}  # type: ignore[typeddict-item]
    if data.get("completionReason") is not None:
        import capo_bedrock_agent_runtime.types.flow_completion_reason

        out["completion_reason"] = (
            capo_bedrock_agent_runtime.types.flow_completion_reason._deserialize_json(
                data["completionReason"]
            )
        )
    else:
        import typing

        out["completion_reason"] = typing.cast(
            "capo_bedrock_agent_runtime.types.flow_completion_reason.FlowCompletionReason",
            "",
        )
    return out


def _deserialize_event_json(message: Message) -> FlowCompletionEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: FlowCompletionEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
