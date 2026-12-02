"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PolicyInformationProviderMethods``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.policy_information_provider_method
    import capo_bedrock_agentcore_control.types.policy_information_provider_method_name

PolicyInformationProviderMethods: TypeAlias = dict[
    "capo_bedrock_agentcore_control.types.policy_information_provider_method_name.PolicyInformationProviderMethodName",
    "capo_bedrock_agentcore_control.types.policy_information_provider_method.PolicyInformationProviderMethod",
]


# --- restJson1 ser/de ---
def serialize_json(input_to_serialize: PolicyInformationProviderMethods) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_bedrock_agentcore_control.types.policy_information_provider_method

        out[key] = (
            capo_bedrock_agentcore_control.types.policy_information_provider_method.serialize_json(
                value
            )
        )
    return out


def deserialize_json(data: dict) -> PolicyInformationProviderMethods:
    out: PolicyInformationProviderMethods = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_bedrock_agentcore_control.types.policy_information_provider_method

        out[key] = (
            capo_bedrock_agentcore_control.types.policy_information_provider_method.deserialize_json(
                value
            )
        )
    return out
