"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#DeleteAgentMemoryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.agent_alias_id
    import capo_bedrock_agent_runtime.types.agent_id
    import capo_bedrock_agent_runtime.types.memory_id
    import capo_bedrock_agent_runtime.types.session_id


class DeleteAgentMemoryRequest(TypedDict, closed=True):
    agent_id: "capo_bedrock_agent_runtime.types.agent_id.AgentId"
    """<p>The unique identifier of the agent to which the alias belongs.</p>"""
    agent_alias_id: "capo_bedrock_agent_runtime.types.agent_alias_id.AgentAliasId"
    """<p>The unique identifier of an alias of an agent.</p>"""
    memory_id: NotRequired["capo_bedrock_agent_runtime.types.memory_id.MemoryId"]
    """<p>The unique identifier of the memory.</p>"""
    session_id: NotRequired["capo_bedrock_agent_runtime.types.session_id.SessionId"]
    """<p>The unique session identifier of the memory.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteAgentMemoryRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteAgentMemoryRequest:
    out: DeleteAgentMemoryRequest = {}  # type: ignore[typeddict-item]
    if data.get("agentId") is not None:
        out["agent_id"] = data["agentId"]
    else:
        out["agent_id"] = ""
    if data.get("agentAliasId") is not None:
        out["agent_alias_id"] = data["agentAliasId"]
    else:
        out["agent_alias_id"] = ""
    if data.get("memoryId") is not None:
        out["memory_id"] = data["memoryId"]
    if data.get("sessionId") is not None:
        out["session_id"] = data["sessionId"]
    return out
