"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#CreatePolicyInformationProviderConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.create_policy_information_provider_configuration
    import capo_bedrock_agentcore_control.types.policy_information_provider_template_id

CreatePolicyInformationProviderConfigurations: TypeAlias = dict[
    "capo_bedrock_agentcore_control.types.policy_information_provider_template_id.PolicyInformationProviderTemplateId",
    "capo_bedrock_agentcore_control.types.create_policy_information_provider_configuration.CreatePolicyInformationProviderConfiguration",
]


# --- restJson1 ser/de ---
def serialize_json(
    input_to_serialize: CreatePolicyInformationProviderConfigurations,
) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_bedrock_agentcore_control.types.create_policy_information_provider_configuration

        out[key] = (
            capo_bedrock_agentcore_control.types.create_policy_information_provider_configuration.serialize_json(
                value
            )
        )
    return out


def deserialize_json(data: dict) -> CreatePolicyInformationProviderConfigurations:
    out: CreatePolicyInformationProviderConfigurations = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_bedrock_agentcore_control.types.create_policy_information_provider_configuration

        out[key] = (
            capo_bedrock_agentcore_control.types.create_policy_information_provider_configuration.deserialize_json(
                value
            )
        )
    return out
