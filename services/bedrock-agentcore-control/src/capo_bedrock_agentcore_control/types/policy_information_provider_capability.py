"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PolicyInformationProviderCapability``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_bedrock_agentcore_control.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.policy_information_provider_methods
    import capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type
    import capo_bedrock_agentcore_control.types.policy_information_provider_parameter_types


class PolicyInformationProviderCapability(TypedDict, closed=True):
    argument_types: "capo_bedrock_agentcore_control.types.policy_information_provider_parameter_types.PolicyInformationProviderParameterTypes"
    """<p>The types of the arguments that the check takes, in order. For example, <code>CheckPoint::Custom</code> takes a profile name as a string, followed by the content to assess as a set.</p>"""
    output_type: "capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type.PolicyInformationProviderParameterType"
    """<p>The type of the result that the check returns.</p>"""
    available_methods: NotRequired[
        "capo_bedrock_agentcore_control.types.policy_information_provider_methods.PolicyInformationProviderMethods"
    ]
    """<p>The methods that you can call on the result of the check, keyed by method name. For example, <code>CheckPoint::Custom</code> offers <code>allowed</code>, and checks with categories offer aggregations such as <code>maxConfidenceScore</code> and <code>count</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PolicyInformationProviderCapability) -> dict:
    out: dict = {}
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
    if "available_methods" in value:
        import capo_bedrock_agentcore_control.types.policy_information_provider_methods

        out["availableMethods"] = (
            capo_bedrock_agentcore_control.types.policy_information_provider_methods.serialize_json(
                value["available_methods"]
            )
        )
    return out


def deserialize_json(data: dict) -> PolicyInformationProviderCapability:
    out: PolicyInformationProviderCapability = {}  # type: ignore[typeddict-item]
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
            "PolicyInformationProviderCapability.output_type required"
        )
    if data.get("availableMethods") is not None:
        import capo_bedrock_agentcore_control.types.policy_information_provider_methods

        out["available_methods"] = (
            capo_bedrock_agentcore_control.types.policy_information_provider_methods.deserialize_json(
                data["availableMethods"]
            )
        )
    return out
