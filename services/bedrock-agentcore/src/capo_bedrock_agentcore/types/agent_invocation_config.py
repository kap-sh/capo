"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#AgentInvocationConfig``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import SerializationError
from capo_bedrock_agentcore.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.agent_core_runtime_invocation


class AgentInvocationConfigAgentCoreRuntimeMember(TypedDict, closed=True):
    agentCoreRuntime: "capo_bedrock_agentcore.types.agent_core_runtime_invocation.AgentCoreRuntimeInvocation"


AgentInvocationConfig: TypeAlias = (
    AgentInvocationConfigAgentCoreRuntimeMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: AgentInvocationConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"AgentInvocationConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "agentCoreRuntime" in value:
        import capo_bedrock_agentcore.types.agent_core_runtime_invocation

        return {
            "agentCoreRuntime": capo_bedrock_agentcore.types.agent_core_runtime_invocation._serialize_json(
                value["agentCoreRuntime"]
            )
        }
    else:
        raise SerializationError("AgentInvocationConfig: no variant present")
