"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#HarnessEnvironmentProviderRequest``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    SerializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.harness_agent_core_runtime_environment_request


class HarnessEnvironmentProviderRequestAgentCoreRuntimeEnvironmentMember(
    TypedDict, closed=True
):
    agentCoreRuntimeEnvironment: "capo_bedrock_agentcore_control.types.harness_agent_core_runtime_environment_request.HarnessAgentCoreRuntimeEnvironmentRequest"


HarnessEnvironmentProviderRequest: TypeAlias = (
    HarnessEnvironmentProviderRequestAgentCoreRuntimeEnvironmentMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: HarnessEnvironmentProviderRequest) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"HarnessEnvironmentProviderRequest: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "agentCoreRuntimeEnvironment" in value:
        import capo_bedrock_agentcore_control.types.harness_agent_core_runtime_environment_request

        return {
            "agentCoreRuntimeEnvironment": capo_bedrock_agentcore_control.types.harness_agent_core_runtime_environment_request._serialize_json(
                value["agentCoreRuntimeEnvironment"]
            )
        }
    else:
        raise SerializationError(
            "HarnessEnvironmentProviderRequest: no variant present"
        )
