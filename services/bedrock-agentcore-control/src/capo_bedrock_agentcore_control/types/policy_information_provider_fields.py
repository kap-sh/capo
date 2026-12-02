"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PolicyInformationProviderFields``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type
    import capo_bedrock_agentcore_control.types.string

PolicyInformationProviderFields: TypeAlias = dict[
    "capo_bedrock_agentcore_control.types.string.String",
    "capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type.PolicyInformationProviderParameterType",
]


# --- restJson1 ser/de ---
def serialize_json(input_to_serialize: PolicyInformationProviderFields) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type

        out[key] = (
            capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type.serialize_json(
                value
            )
        )
    return out


def deserialize_json(data: dict) -> PolicyInformationProviderFields:
    out: PolicyInformationProviderFields = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type

        out[key] = (
            capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type.deserialize_json(
                value
            )
        )
    return out
