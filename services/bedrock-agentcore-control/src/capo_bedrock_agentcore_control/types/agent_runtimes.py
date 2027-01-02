"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#AgentRuntimes``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.agent_runtime

AgentRuntimes: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.agent_runtime.AgentRuntime"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AgentRuntimes:
    import capo_bedrock_agentcore_control.types.agent_runtime

    out: AgentRuntimes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore_control.types.agent_runtime._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: AgentRuntimes) -> list[Any]:
    import capo_bedrock_agentcore_control.types.agent_runtime

    return [
        capo_bedrock_agentcore_control.types.agent_runtime._redact_sensitive(item)
        for item in value
    ]
