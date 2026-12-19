"""Generated from Smithy shape ``com.amazonaws.coda#CreateDelegationInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.access_group_arn
    import capo_coda.types.client_token
    import capo_coda.types.delegation_capability_parameter_list
    import capo_coda.types.delegation_target
    import capo_coda.types.description
    import capo_coda.types.package_arn
    import capo_coda.types.role_tag_map
    import capo_coda.types.tag_map
    import capo_coda.types.target_name
    import capo_coda.types.timestamp


class CreateDelegationInput(TypedDict, closed=True):
    client_token: NotRequired["capo_coda.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    package_arn: "capo_coda.types.package_arn.PackageArn"
    """<p>The ARN of the package to delegate. You must own the package.</p>"""
    default_access_group_arn: "capo_coda.types.access_group_arn.AccessGroupArn"
    """<p>The ARN of the access group that capability grants are associated with when the delegation is accepted. You must own the access group.</p>"""
    target: "capo_coda.types.delegation_target.DelegationTarget"
    """<p>The customer target: a single account, an entire organization, or specific organizational units (OUs). The target account, or the management account of the target organization, cannot be your account.</p>"""
    target_name: NotRequired["capo_coda.types.target_name.TargetName"]
    """<p>A label that you assign to the delegation's target, such as the customer's name. It cannot be changed after creation.</p>"""
    expires_at: "capo_coda.types.timestamp.Timestamp"
    """<p>The date and time when the delegation and its grants expire. The value must be at least 8 days after the request and no later than 23:59:59 UTC on the date 3 calendar years after the UTC date of the request (February 28 for a request on February 29). Both bounds are inclusive.</p>"""
    description: NotRequired["capo_coda.types.description.Description"]
    """<p>A description of the delegation. It is returned only to you, the service provider that created the delegation, and cannot be changed after creation.</p>"""
    capability_parameters: NotRequired[
        "capo_coda.types.delegation_capability_parameter_list.DelegationCapabilityParameterList"
    ]
    """<p>Per-capability inputs for the package's capabilities, one entry per capability, keyed by capability ARN. An entry can set parameter values and a <code>RoleName</code> to use for the capability in place of its <code>DefaultRoleName</code>. An entry that sets neither has no effect.</p>"""
    role_tags: NotRequired["capo_coda.types.role_tag_map.RoleTagMap"]
    """<p>The tags to apply to the IAM roles provisioned in linked accounts. Tag keys cannot begin with <code>aws:</code> or <code>coda:</code>.</p>"""
    tags: NotRequired["capo_coda.types.tag_map.TagMap"]
    """<p>The tags to attach to the delegation.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CreateDelegationInput) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    out["PackageArn"] = value["package_arn"]
    out["DefaultAccessGroupArn"] = value["default_access_group_arn"]
    import capo_coda.types.delegation_target

    out["Target"] = capo_coda.types.delegation_target.serialize_aws_json_1_0(
        value["target"]
    )
    if "target_name" in value:
        out["TargetName"] = value["target_name"]
    import capo_coda.types.timestamp

    out["ExpiresAt"] = capo_coda.types.timestamp.serialize_aws_json_1_0(
        value["expires_at"]
    )
    if "description" in value:
        out["Description"] = value["description"]
    if "capability_parameters" in value:
        import capo_coda.types.delegation_capability_parameter_list

        out["CapabilityParameters"] = (
            capo_coda.types.delegation_capability_parameter_list.serialize_aws_json_1_0(
                value["capability_parameters"]
            )
        )
    if "role_tags" in value:
        import capo_coda.types.role_tag_map

        out["RoleTags"] = capo_coda.types.role_tag_map.serialize_aws_json_1_0(
            value["role_tags"]
        )
    if "tags" in value:
        import capo_coda.types.tag_map

        out["Tags"] = capo_coda.types.tag_map.serialize_aws_json_1_0(value["tags"])
    return out


def deserialize_aws_json_1_0(data: dict) -> CreateDelegationInput:
    out: CreateDelegationInput = {}  # type: ignore[typeddict-item]
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    if data.get("PackageArn") is not None:
        out["package_arn"] = data["PackageArn"]
    else:
        out["package_arn"] = ""
    if data.get("DefaultAccessGroupArn") is not None:
        out["default_access_group_arn"] = data["DefaultAccessGroupArn"]
    else:
        out["default_access_group_arn"] = ""
    if data.get("Target") is not None:
        import capo_coda.types.delegation_target

        out["target"] = capo_coda.types.delegation_target.deserialize_aws_json_1_0(
            data["Target"]
        )
    else:
        out["target"] = {"$unknown": {"name": ""}}
    if data.get("TargetName") is not None:
        out["target_name"] = data["TargetName"]
    if data.get("ExpiresAt") is not None:
        import capo_coda.types.timestamp

        out["expires_at"] = capo_coda.types.timestamp.deserialize_aws_json_1_0(
            data["ExpiresAt"]
        )
    else:
        import datetime

        out["expires_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("CapabilityParameters") is not None:
        import capo_coda.types.delegation_capability_parameter_list

        out["capability_parameters"] = (
            capo_coda.types.delegation_capability_parameter_list.deserialize_aws_json_1_0(
                data["CapabilityParameters"]
            )
        )
    if data.get("RoleTags") is not None:
        import capo_coda.types.role_tag_map

        out["role_tags"] = capo_coda.types.role_tag_map.deserialize_aws_json_1_0(
            data["RoleTags"]
        )
    if data.get("Tags") is not None:
        import capo_coda.types.tag_map

        out["tags"] = capo_coda.types.tag_map.deserialize_aws_json_1_0(data["Tags"])
    return out


def redact_sensitive(value: CreateDelegationInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "target_name" in value:
        out["target_name"] = "*** Sensitive Data Redacted ***"
    if "capability_parameters" in value:
        import capo_coda.types.delegation_capability_parameter_list

        out["capability_parameters"] = (
            capo_coda.types.delegation_capability_parameter_list.redact_sensitive(
                value["capability_parameters"]
            )
        )
    return out
