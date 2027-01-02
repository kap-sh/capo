"""Generated from Smithy shape ``com.amazonaws.coda#DelegationCapability``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.capability_arn
    import capo_coda.types.capability_name
    import capo_coda.types.description
    import capo_coda.types.grant_type
    import capo_coda.types.managed_policy_arn_list
    import capo_coda.types.parameter_value_list
    import capo_coda.types.policy_document
    import capo_coda.types.role_name


class DelegationCapability(TypedDict, closed=True):
    capability_arn: "capo_coda.types.capability_arn.CapabilityArn"
    """<p>The ARN of the capability.</p>"""
    capability_name: NotRequired["capo_coda.types.capability_name.CapabilityName"]
    """<p>The name of the capability as it was when the delegation was created.</p>"""
    description: NotRequired["capo_coda.types.description.Description"]
    """<p>A description of the capability as it was when the delegation was created. It is returned only to the service provider that created the delegation.</p>"""
    grant_type: NotRequired["capo_coda.types.grant_type.GrantType"]
    """<p>The type of capability grant that the capability provisions.</p>"""
    role_name: NotRequired["capo_coda.types.role_name.RoleName"]
    """<p>The name of the IAM role provisioned in each linked account for the capability. This member is present only when the capability provisions an IAM role and a role name is set.</p>"""
    parameters: NotRequired["capo_coda.types.parameter_value_list.ParameterValueList"]
    """<p>The parameter values supplied for the capability on the delegation.</p>"""
    managed_policy_arns: NotRequired[
        "capo_coda.types.managed_policy_arn_list.ManagedPolicyArnList"
    ]
    """<p>The ARNs of the Amazon Web Services managed policies attached to the role.</p>"""
    policy_document: NotRequired["capo_coda.types.policy_document.PolicyDocument"]
    """<p>The inline IAM policy template of the capability as it was when the delegation was created. Variables are not substituted.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DelegationCapability:
    out: DelegationCapability = {}  # type: ignore[typeddict-item]
    if data.get("CapabilityArn") is not None:
        out["capability_arn"] = data["CapabilityArn"]
    else:
        out["capability_arn"] = ""
    if data.get("CapabilityName") is not None:
        out["capability_name"] = data["CapabilityName"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("GrantType") is not None:
        import capo_coda.types.grant_type

        out["grant_type"] = capo_coda.types.grant_type._deserialize_aws_json_1_0(
            data["GrantType"]
        )
    if data.get("RoleName") is not None:
        out["role_name"] = data["RoleName"]
    if data.get("Parameters") is not None:
        import capo_coda.types.parameter_value_list

        out["parameters"] = (
            capo_coda.types.parameter_value_list._deserialize_aws_json_1_0(
                data["Parameters"]
            )
        )
    if data.get("ManagedPolicyArns") is not None:
        import capo_coda.types.managed_policy_arn_list

        out["managed_policy_arns"] = (
            capo_coda.types.managed_policy_arn_list._deserialize_aws_json_1_0(
                data["ManagedPolicyArns"]
            )
        )
    if data.get("PolicyDocument") is not None:
        out["policy_document"] = data["PolicyDocument"]
    return out


def _redact_sensitive(value: DelegationCapability) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "parameters" in value:
        import capo_coda.types.parameter_value_list

        out["parameters"] = capo_coda.types.parameter_value_list._redact_sensitive(
            value["parameters"]
        )
    return out
