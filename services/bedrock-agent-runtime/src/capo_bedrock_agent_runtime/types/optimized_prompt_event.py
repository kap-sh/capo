"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#OptimizedPromptEvent``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_bedrock_agent_runtime._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.optimized_prompt


class OptimizedPromptEvent(TypedDict, closed=True):
    optimized_prompt: NotRequired[
        "capo_bedrock_agent_runtime.types.optimized_prompt.OptimizedPrompt"
    ]
    """<p>Contains information about the optimized prompt.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OptimizedPromptEvent:
    out: OptimizedPromptEvent = {}  # type: ignore[typeddict-item]
    if data.get("optimizedPrompt") is not None:
        import capo_bedrock_agent_runtime.types.optimized_prompt

        out["optimized_prompt"] = (
            capo_bedrock_agent_runtime.types.optimized_prompt._deserialize_json(
                data["optimizedPrompt"]
            )
        )
    return out


def _deserialize_event_json(message: Message) -> OptimizedPromptEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: OptimizedPromptEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
