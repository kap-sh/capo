"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#AgentInvocationDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import DeserializationError
from capo_bedrock_agentcore.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.agent_core_runtime_invocation_details


class AgentInvocationDetailsAgentCoreRuntimeMember(TypedDict, closed=True):
    agentCoreRuntime: "capo_bedrock_agentcore.types.agent_core_runtime_invocation_details.AgentCoreRuntimeInvocationDetails"


AgentInvocationDetails: TypeAlias = (
    AgentInvocationDetailsAgentCoreRuntimeMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AgentInvocationDetails:
    if data.get("agentCoreRuntime") is not None:
        import capo_bedrock_agentcore.types.agent_core_runtime_invocation_details

        return {
            "agentCoreRuntime": capo_bedrock_agentcore.types.agent_core_runtime_invocation_details._deserialize_json(
                data["agentCoreRuntime"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("AgentInvocationDetails: no recognized variant key")
