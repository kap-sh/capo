"""Generated from Smithy shape ``com.amazonaws.coda#CreateCapabilityInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.capability_name
    import capo_coda.types.capability_parameter_definition_list
    import capo_coda.types.capability_type
    import capo_coda.types.client_token
    import capo_coda.types.description
    import capo_coda.types.managed_policy_arn_list
    import capo_coda.types.policy_document
    import capo_coda.types.role_name
    import capo_coda.types.tag_map


class CreateCapabilityInput(TypedDict, closed=True):
    client_token: NotRequired["capo_coda.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    name: "capo_coda.types.capability_name.CapabilityName"
    """<p>The name of the capability. Names do not have to be unique.</p>"""
    type: "capo_coda.types.capability_type.CapabilityType"
    """<p>The type of the capability. A <code>DELEGATION_AND_ACCESS</code> capability must specify <code>ManagedPolicyArns</code>, <code>PolicyDocument</code>, or both. A <code>DELEGATION_ONLY</code> capability cannot specify <code>DefaultRoleName</code>, <code>ManagedPolicyArns</code>, or <code>PolicyDocument</code>.</p>"""
    description: NotRequired["capo_coda.types.description.Description"]
    """<p>A description of the capability. In a delegation that includes the capability, it is returned only to the service provider that created the delegation.</p>"""
    default_role_name: NotRequired["capo_coda.types.role_name.RoleName"]
    """<p>The default name for the IAM role provisioned in linked accounts.</p>"""
    managed_policy_arns: NotRequired[
        "capo_coda.types.managed_policy_arn_list.ManagedPolicyArnList"
    ]
    """<p>The ARNs of the Amazon Web Services managed policies to attach to the role. Each ARN must identify an existing Amazon Web Services managed policy.</p>"""
    policy_document: NotRequired["capo_coda.types.policy_document.PolicyDocument"]
    """<p>The inline IAM policy template of the capability. String values can use <code>{{AccountId}}</code>, which resolves to the account that each role is created in, and <code>{{params.&lt;name&gt;}}</code>, where <code>&lt;name&gt;</code> is a parameter declared in <code>ParameterDefinitions</code>. If the template contains any other <code>{{...}}</code> text, the request fails. With its variables resolved, the document must be a valid IAM identity-based policy of at most 10,240 characters, not counting white space.</p>"""
    parameter_definitions: NotRequired[
        "capo_coda.types.capability_parameter_definition_list.CapabilityParameterDefinitionList"
    ]
    """<p>The parameters that the capability accepts.</p>"""
    tags: NotRequired["capo_coda.types.tag_map.TagMap"]
    """<p>The tags to attach to the capability.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CreateCapabilityInput) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    out["Name"] = value["name"]
    import capo_coda.types.capability_type

    out["Type"] = capo_coda.types.capability_type.serialize_aws_json_1_0(value["type"])
    if "description" in value:
        out["Description"] = value["description"]
    if "default_role_name" in value:
        out["DefaultRoleName"] = value["default_role_name"]
    if "managed_policy_arns" in value:
        import capo_coda.types.managed_policy_arn_list

        out["ManagedPolicyArns"] = (
            capo_coda.types.managed_policy_arn_list.serialize_aws_json_1_0(
                value["managed_policy_arns"]
            )
        )
    if "policy_document" in value:
        out["PolicyDocument"] = value["policy_document"]
    if "parameter_definitions" in value:
        import capo_coda.types.capability_parameter_definition_list

        out["ParameterDefinitions"] = (
            capo_coda.types.capability_parameter_definition_list.serialize_aws_json_1_0(
                value["parameter_definitions"]
            )
        )
    if "tags" in value:
        import capo_coda.types.tag_map

        out["Tags"] = capo_coda.types.tag_map.serialize_aws_json_1_0(value["tags"])
    return out


def deserialize_aws_json_1_0(data: dict) -> CreateCapabilityInput:
    out: CreateCapabilityInput = {}  # type: ignore[typeddict-item]
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Type") is not None:
        import capo_coda.types.capability_type

        out["type"] = capo_coda.types.capability_type.deserialize_aws_json_1_0(
            data["Type"]
        )
    else:
        import typing

        out["type"] = typing.cast("capo_coda.types.capability_type.CapabilityType", "")
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("DefaultRoleName") is not None:
        out["default_role_name"] = data["DefaultRoleName"]
    if data.get("ManagedPolicyArns") is not None:
        import capo_coda.types.managed_policy_arn_list

        out["managed_policy_arns"] = (
            capo_coda.types.managed_policy_arn_list.deserialize_aws_json_1_0(
                data["ManagedPolicyArns"]
            )
        )
    if data.get("PolicyDocument") is not None:
        out["policy_document"] = data["PolicyDocument"]
    if data.get("ParameterDefinitions") is not None:
        import capo_coda.types.capability_parameter_definition_list

        out["parameter_definitions"] = (
            capo_coda.types.capability_parameter_definition_list.deserialize_aws_json_1_0(
                data["ParameterDefinitions"]
            )
        )
    if data.get("Tags") is not None:
        import capo_coda.types.tag_map

        out["tags"] = capo_coda.types.tag_map.deserialize_aws_json_1_0(data["Tags"])
    return out
