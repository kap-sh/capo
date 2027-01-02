"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PolicyInformationProviderConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.policy_information_provider_configuration
    import capo_bedrock_agentcore_control.types.policy_information_provider_template_id

PolicyInformationProviderConfigurations: TypeAlias = dict[
    "capo_bedrock_agentcore_control.types.policy_information_provider_template_id.PolicyInformationProviderTemplateId",
    "capo_bedrock_agentcore_control.types.policy_information_provider_configuration.PolicyInformationProviderConfiguration",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PolicyInformationProviderConfigurations:
    out: PolicyInformationProviderConfigurations = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_bedrock_agentcore_control.types.policy_information_provider_configuration

        out[key] = (
            capo_bedrock_agentcore_control.types.policy_information_provider_configuration._deserialize_json(
                value
            )
        )
    return out
