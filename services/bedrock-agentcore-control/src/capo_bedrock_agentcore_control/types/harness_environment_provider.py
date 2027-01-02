"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#HarnessEnvironmentProvider``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    DeserializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.harness_agent_core_runtime_environment


class HarnessEnvironmentProviderAgentCoreRuntimeEnvironmentMember(
    TypedDict, closed=True
):
    agentCoreRuntimeEnvironment: "capo_bedrock_agentcore_control.types.harness_agent_core_runtime_environment.HarnessAgentCoreRuntimeEnvironment"


HarnessEnvironmentProvider: TypeAlias = (
    HarnessEnvironmentProviderAgentCoreRuntimeEnvironmentMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> HarnessEnvironmentProvider:
    if data.get("agentCoreRuntimeEnvironment") is not None:
        import capo_bedrock_agentcore_control.types.harness_agent_core_runtime_environment

        return {
            "agentCoreRuntimeEnvironment": capo_bedrock_agentcore_control.types.harness_agent_core_runtime_environment._deserialize_json(
                data["agentCoreRuntimeEnvironment"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "HarnessEnvironmentProvider: no recognized variant key"
        )
