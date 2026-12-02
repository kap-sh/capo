"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PolicyInformationProviderParameterType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.policy_information_provider_fields
    import capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type
    import capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type_name
    import capo_bedrock_agentcore_control.types.policy_information_provider_required_fields


class PolicyInformationProviderParameterType(TypedDict, closed=True):
    parameter_type: "capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type_name.PolicyInformationProviderParameterTypeName"
    """<p>The kind of value. Valid values:</p> <dl> <dt>string</dt> <dd> <p>A string.</p> </dd> <dt>integer</dt> <dd> <p>An integer.</p> </dd> <dt>long</dt> <dd> <p>A long integer.</p> </dd> <dt>bool</dt> <dd> <p>A Boolean value.</p> </dd> <dt>decimal</dt> <dd> <p>A decimal number.</p> </dd> <dt>set</dt> <dd> <p>A set of values of the type in <code>items</code>.</p> </dd> <dt>record</dt> <dd> <p>A record with the fields in <code>fields</code>.</p> </dd> </dl>"""
    items: NotRequired[
        "capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type.PolicyInformationProviderParameterType"
    ]
    """<p>The type of the elements, when <code>parameterType</code> is <code>set</code>.</p>"""
    fields: NotRequired[
        "capo_bedrock_agentcore_control.types.policy_information_provider_fields.PolicyInformationProviderFields"
    ]
    """<p>The fields and their types, keyed by field name, when <code>parameterType</code> is <code>record</code>.</p>"""
    required: NotRequired[
        "capo_bedrock_agentcore_control.types.policy_information_provider_required_fields.PolicyInformationProviderRequiredFields"
    ]
    """<p>The names of the fields that are always present, when <code>parameterType</code> is <code>record</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PolicyInformationProviderParameterType) -> dict:
    out: dict = {}
    import capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type_name

    out["paramType"] = (
        capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type_name.serialize_json(
            value["parameter_type"]
        )
    )
    if "items" in value:
        import capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type

        out["items"] = (
            capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type.serialize_json(
                value["items"]
            )
        )
    if "fields" in value:
        import capo_bedrock_agentcore_control.types.policy_information_provider_fields

        out["fields"] = (
            capo_bedrock_agentcore_control.types.policy_information_provider_fields.serialize_json(
                value["fields"]
            )
        )
    if "required" in value:
        import capo_bedrock_agentcore_control.types.policy_information_provider_required_fields

        out["required"] = (
            capo_bedrock_agentcore_control.types.policy_information_provider_required_fields.serialize_json(
                value["required"]
            )
        )
    return out


def deserialize_json(data: dict) -> PolicyInformationProviderParameterType:
    out: PolicyInformationProviderParameterType = {}  # type: ignore[typeddict-item]
    if data.get("paramType") is not None:
        import capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type_name

        out["parameter_type"] = (
            capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type_name.deserialize_json(
                data["paramType"]
            )
        )
    else:
        import typing

        out["parameter_type"] = typing.cast(
            "capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type_name.PolicyInformationProviderParameterTypeName",
            "",
        )
    if data.get("items") is not None:
        import capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type

        out["items"] = (
            capo_bedrock_agentcore_control.types.policy_information_provider_parameter_type.deserialize_json(
                data["items"]
            )
        )
    if data.get("fields") is not None:
        import capo_bedrock_agentcore_control.types.policy_information_provider_fields

        out["fields"] = (
            capo_bedrock_agentcore_control.types.policy_information_provider_fields.deserialize_json(
                data["fields"]
            )
        )
    if data.get("required") is not None:
        import capo_bedrock_agentcore_control.types.policy_information_provider_required_fields

        out["required"] = (
            capo_bedrock_agentcore_control.types.policy_information_provider_required_fields.deserialize_json(
                data["required"]
            )
        )
    return out
