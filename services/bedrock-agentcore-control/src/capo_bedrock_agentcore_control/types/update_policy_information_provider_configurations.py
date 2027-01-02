"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#UpdatePolicyInformationProviderConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.policy_information_provider_template_id
    import capo_bedrock_agentcore_control.types.updated_policy_information_provider_configuration

UpdatePolicyInformationProviderConfigurations: TypeAlias = dict[
    "capo_bedrock_agentcore_control.types.policy_information_provider_template_id.PolicyInformationProviderTemplateId",
    "capo_bedrock_agentcore_control.types.updated_policy_information_provider_configuration.UpdatedPolicyInformationProviderConfiguration",
]


# --- restJson1 ser/de ---
def _serialize_json(
    input_to_serialize: UpdatePolicyInformationProviderConfigurations,
) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_bedrock_agentcore_control.types.updated_policy_information_provider_configuration

        out[key] = (
            capo_bedrock_agentcore_control.types.updated_policy_information_provider_configuration._serialize_json(
                value
            )
        )
    return out
