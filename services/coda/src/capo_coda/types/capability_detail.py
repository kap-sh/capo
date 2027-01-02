"""Generated from Smithy shape ``com.amazonaws.coda#CapabilityDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.capability_arn
    import capo_coda.types.capability_name
    import capo_coda.types.capability_parameter_definition_list
    import capo_coda.types.capability_type
    import capo_coda.types.description
    import capo_coda.types.managed_policy_arn_list
    import capo_coda.types.owner_type
    import capo_coda.types.policy_document
    import capo_coda.types.role_name
    import capo_coda.types.tag_map
    import capo_coda.types.timestamp


class CapabilityDetail(TypedDict, closed=True):
    capability_arn: "capo_coda.types.capability_arn.CapabilityArn"
    """<p>The ARN of the capability.</p>"""
    owner_type: "capo_coda.types.owner_type.OwnerType"
    """<p>The type of owner of the capability.</p>"""
    name: "capo_coda.types.capability_name.CapabilityName"
    """<p>The name of the capability.</p>"""
    description: NotRequired["capo_coda.types.description.Description"]
    """<p>A description of the capability.</p>"""
    type: "capo_coda.types.capability_type.CapabilityType"
    """<p>The type of the capability.</p>"""
    default_role_name: NotRequired["capo_coda.types.role_name.RoleName"]
    """<p>The default name for the IAM role provisioned in linked accounts.</p>"""
    created_at: "capo_coda.types.timestamp.Timestamp"
    """<p>The date and time when the capability was created.</p>"""
    updated_at: "capo_coda.types.timestamp.Timestamp"
    """<p>The date and time when the capability was last updated.</p>"""
    managed_policy_arns: NotRequired[
        "capo_coda.types.managed_policy_arn_list.ManagedPolicyArnList"
    ]
    """<p>The ARNs of the Amazon Web Services managed policies attached to the role.</p>"""
    policy_document: NotRequired["capo_coda.types.policy_document.PolicyDocument"]
    """<p>The inline IAM policy template of a <code>DELEGATION_AND_ACCESS</code> capability. String values can use <code>{{AccountId}}</code>, which resolves to the account that each role is created in, and <code>{{params.&lt;name&gt;}}</code>, where <code>&lt;name&gt;</code> is a parameter declared in <code>ParameterDefinitions</code>.</p>"""
    parameter_definitions: NotRequired[
        "capo_coda.types.capability_parameter_definition_list.CapabilityParameterDefinitionList"
    ]
    """<p>The parameters that the capability accepts.</p>"""
    tags: NotRequired["capo_coda.types.tag_map.TagMap"]
    """<p>The tags attached to the capability.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CapabilityDetail:
    out: CapabilityDetail = {}  # type: ignore[typeddict-item]
    if data.get("CapabilityArn") is not None:
        out["capability_arn"] = data["CapabilityArn"]
    else:
        out["capability_arn"] = ""
    if data.get("OwnerType") is not None:
        import capo_coda.types.owner_type

        out["owner_type"] = capo_coda.types.owner_type._deserialize_aws_json_1_0(
            data["OwnerType"]
        )
    else:
        import typing

        out["owner_type"] = typing.cast("capo_coda.types.owner_type.OwnerType", "")
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Type") is not None:
        import capo_coda.types.capability_type

        out["type"] = capo_coda.types.capability_type._deserialize_aws_json_1_0(
            data["Type"]
        )
    else:
        import typing

        out["type"] = typing.cast("capo_coda.types.capability_type.CapabilityType", "")
    if data.get("DefaultRoleName") is not None:
        out["default_role_name"] = data["DefaultRoleName"]
    if data.get("CreatedAt") is not None:
        import capo_coda.types.timestamp

        out["created_at"] = capo_coda.types.timestamp._deserialize_aws_json_1_0(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("UpdatedAt") is not None:
        import capo_coda.types.timestamp

        out["updated_at"] = capo_coda.types.timestamp._deserialize_aws_json_1_0(
            data["UpdatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("ManagedPolicyArns") is not None:
        import capo_coda.types.managed_policy_arn_list

        out["managed_policy_arns"] = (
            capo_coda.types.managed_policy_arn_list._deserialize_aws_json_1_0(
                data["ManagedPolicyArns"]
            )
        )
    if data.get("PolicyDocument") is not None:
        out["policy_document"] = data["PolicyDocument"]
    if data.get("ParameterDefinitions") is not None:
        import capo_coda.types.capability_parameter_definition_list

        out["parameter_definitions"] = (
            capo_coda.types.capability_parameter_definition_list._deserialize_aws_json_1_0(
                data["ParameterDefinitions"]
            )
        )
    if data.get("Tags") is not None:
        import capo_coda.types.tag_map

        out["tags"] = capo_coda.types.tag_map._deserialize_aws_json_1_0(data["Tags"])
    return out
