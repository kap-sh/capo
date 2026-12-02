"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PolicyInformationProviderMethod``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type
    import capo_bedrock_agentcore_control.types.policy_information_provider_parameter_types


class PolicyInformationProviderMethod(TypedDict, closed=True):
    input_type: "capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type.PolicyInformationProviderParameterType"
    """<p>The type of the value that the method is called on.</p>"""
    argument_types: "capo_bedrock_agentcore_control.types.policy_information_provider_parameter_types.PolicyInformationProviderParameterTypes"
    """<p>The types of the arguments that the method takes, in order. The list is empty when the method takes no arguments.</p>"""
    output_type: "capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type.PolicyInformationProviderParameterType"
    """<p>The type of the value that the method returns.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PolicyInformationProviderMethod) -> dict:
    out: dict = {}
    import capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type

    out["inputType"] = (
        capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type.serialize_json(
            value["input_type"]
        )
    )
    import capo_bedrock_agentcore_control.types.policy_information_provider_parameter_types

    out["argumentTypes"] = (
        capo_bedrock_agentcore_control.types.policy_information_provider_parameter_types.serialize_json(
            value["argument_types"]
        )
    )
    import capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type

    out["outputType"] = (
        capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type.serialize_json(
            value["output_type"]
        )
    )
    return out


def deserialize_json(data: dict) -> PolicyInformationProviderMethod:
    out: PolicyInformationProviderMethod = {}  # type: ignore[typeddict-item]
    if data.get("inputType") is not None:
        import capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type

        out["input_type"] = (
            capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type.deserialize_json(
                data["inputType"]
            )
        )
    else:
        raise DeserializationError(
            "PolicyInformationProviderMethod.input_type required"
        )
    if data.get("argumentTypes") is not None:
        import capo_bedrock_agentcore_control.types.policy_information_provider_parameter_types

        out["argument_types"] = (
            capo_bedrock_agentcore_control.types.policy_information_provider_parameter_types.deserialize_json(
                data["argumentTypes"]
            )
        )
    else:
        out["argument_types"] = []
    if data.get("outputType") is not None:
        import capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type

        out["output_type"] = (
            capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type.deserialize_json(
                data["outputType"]
            )
        )
    else:
        raise DeserializationError(
            "PolicyInformationProviderMethod.output_type required"
        )
    return out
