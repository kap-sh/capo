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
def serialize_json(input_to_serialize: PolicyInformationProviderCapabilities) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_bedrock_agentcore_control.types.policy_information_provider_capability

        out[key] = (
            capo_bedrock_agentcore_control.types.policy_information_provider_capability.serialize_json(
                value
            )
        )
    return out


def deserialize_json(data: dict) -> PolicyInformationProviderCapabilities:
    out: PolicyInformationProviderCapabilities = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_bedrock_agentcore_control.types.policy_information_provider_capability

        out[key] = (
            capo_bedrock_agentcore_control.types.policy_information_provider_capability.deserialize_json(
                value
            )
        )
    return out
