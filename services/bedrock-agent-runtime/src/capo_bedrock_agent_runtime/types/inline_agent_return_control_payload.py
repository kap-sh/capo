"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#InlineAgentReturnControlPayload``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_bedrock_agent_runtime._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.invocation_inputs


class InlineAgentReturnControlPayload(TypedDict, closed=True):
    invocation_inputs: NotRequired[
        "capo_bedrock_agent_runtime.types.invocation_inputs.InvocationInputs"
    ]
    """<p>A list of objects that contain information about the parameters and inputs that need to be sent into the API operation or function, based on what the agent determines from its session with the user.</p>"""
    invocation_id: NotRequired["str"]
    """<p>The identifier of the action group invocation. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InlineAgentReturnControlPayload:
    out: InlineAgentReturnControlPayload = {}  # type: ignore[typeddict-item]
    if data.get("invocationInputs") is not None:
        import capo_bedrock_agent_runtime.types.invocation_inputs

        out["invocation_inputs"] = (
            capo_bedrock_agent_runtime.types.invocation_inputs._deserialize_json(
                data["invocationInputs"]
            )
        )
    if data.get("invocationId") is not None:
        out["invocation_id"] = data["invocationId"]
    return out


def _deserialize_event_json(message: Message) -> InlineAgentReturnControlPayload:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: InlineAgentReturnControlPayload = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
