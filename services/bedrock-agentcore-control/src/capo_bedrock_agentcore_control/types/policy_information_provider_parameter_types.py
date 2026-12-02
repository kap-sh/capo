"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PolicyInformationProviderParameterTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type

PolicyInformationProviderParameterTypes: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type.PolicyInformationProviderParameterType"
]


# --- restJson1 ser/de ---
def serialize_json(value: PolicyInformationProviderParameterTypes) -> list:
    import capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type.serialize_json(
                item
            )
        )
    return out


def deserialize_json(data: list) -> PolicyInformationProviderParameterTypes:
    import capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type

    out: PolicyInformationProviderParameterTypes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type.deserialize_json(
                item
            )
        )
    return out
