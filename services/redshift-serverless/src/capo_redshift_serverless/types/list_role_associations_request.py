"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#ListRoleAssociationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.amazon_resource_name
    import capo_redshift_serverless.types.role_type_name


class ListRoleAssociationsRequest(TypedDict, closed=True):
    target_arn: "capo_redshift_serverless.types.amazon_resource_name.AmazonResourceName"
    """<p>The Amazon Resource Name (ARN) of the default endpoint. Only <code>express-default</code> is supported, and it must be in the same Amazon Web Services account as the caller. The ARN format is <code>arn:aws-partition:redshift-serverless:region:account-id:workgroup/express/express-default</code>, for example <code>arn:aws:redshift-serverless:us-east-1:111122223333:workgroup/express/express-default</code>.</p>"""
    role_type: NotRequired["capo_redshift_serverless.types.role_type_name.RoleTypeName"]
    """<p>The case-sensitive system-defined role to list principals for. Valid values are <code>sys:superuser</code>, <code>sys:operator</code>, <code>sys:dba</code>, <code>sys:secadmin</code>, and <code>sys:monitor</code>. When omitted, returns all existing role associations for the target, grouped by role type.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListRoleAssociationsRequest) -> dict:
    out: dict = {}
    out["targetArn"] = value["target_arn"]
    if "role_type" in value:
        out["roleType"] = value["role_type"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ListRoleAssociationsRequest:
    out: ListRoleAssociationsRequest = {}  # type: ignore[typeddict-item]
    if data.get("targetArn") is not None:
        out["target_arn"] = data["targetArn"]
    else:
        out["target_arn"] = ""
    if data.get("roleType") is not None:
        out["role_type"] = data["roleType"]
    return out
