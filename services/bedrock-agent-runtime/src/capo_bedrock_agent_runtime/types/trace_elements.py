"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#TraceElements``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agent_runtime.errors import DeserializationError
from capo_bedrock_agent_runtime.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.agent_traces


class TraceElementsAgentTracesMember(TypedDict, closed=True):
    agentTraces: "capo_bedrock_agent_runtime.types.agent_traces.AgentTraces"


TraceElements: TypeAlias = TraceElementsAgentTracesMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TraceElements:
    if data.get("agentTraces") is not None:
        import capo_bedrock_agent_runtime.types.agent_traces

        return {
            "agentTraces": capo_bedrock_agent_runtime.types.agent_traces._deserialize_json(
                data["agentTraces"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("TraceElements: no recognized variant key")
