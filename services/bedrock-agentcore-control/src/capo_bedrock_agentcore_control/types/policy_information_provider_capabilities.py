"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PolicyInformationProviderCapabilities``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.policy_information_provider_capability
    import capo_bedrock_agentcore_control.types.policy_information_provider_capability_name

PolicyInformationProviderCapabilities: TypeAlias = dict[
    "capo_bedrock_agentcore_control.types.policy_information_provider_capability_name.PolicyInformationProviderCapabilityName",
    "capo_bedrock_agentcore_control.types.policy_information_provider_capability.PolicyInformationProviderCapability",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PolicyInformationProviderCapabilities:
    out: PolicyInformationProviderCapabilities = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_bedrock_agentcore_control.types.policy_information_provider_capability

        out[key] = (
            capo_bedrock_agentcore_control.types.policy_information_provider_capability._deserialize_json(
                value
            )
        )
    return out
