"""Generated from Smithy shape ``com.amazonaws.ssoadmin#CreateAccountAssignmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.instance_arn
    import capo_sso_admin.types.permission_set_arn
    import capo_sso_admin.types.principal_id
    import capo_sso_admin.types.principal_type
    import capo_sso_admin.types.target_id
    import capo_sso_admin.types.target_type


class CreateAccountAssignmentRequest(TypedDict, closed=True):
    instance_arn: "capo_sso_admin.types.instance_arn.InstanceArn"
    """<p>The ARN of the IAM Identity Center instance under which the operation will be executed. For more information about ARNs, see <a href="/general/latest/gr/aws-arns-and-namespaces.html">Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces</a> in the <i>Amazon Web Services General Reference</i>.</p>"""
    target_id: "capo_sso_admin.types.target_id.TargetId"
    """<p>TargetID is an Amazon Web Services account identifier, (For example, 123456789012).</p>"""
    target_type: "capo_sso_admin.types.target_type.TargetType"
    """<p>The entity type for which the assignment will be created.</p>"""
    permission_set_arn: "capo_sso_admin.types.permission_set_arn.PermissionSetArn"
    """<p>The ARN of the permission set that the admin wants to grant the principal access to.</p>"""
    principal_type: "capo_sso_admin.types.principal_type.PrincipalType"
    """<p>The entity type for which the assignment will be created.</p>"""
    principal_id: "capo_sso_admin.types.principal_id.PrincipalId"
    """<p>An identifier for an object in IAM Identity Center, such as a user or group. PrincipalIds are GUIDs (For example, f81d4fae-7dec-11d0-a765-00a0c91e6bf6). For more information about PrincipalIds in IAM Identity Center, see the <a href="/singlesignon/latest/IdentityStoreAPIReference/welcome.html">IAM Identity Center Identity Store API Reference</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateAccountAssignmentRequest) -> dict:
    out: dict = {}
    out["InstanceArn"] = value["instance_arn"]
    out["TargetId"] = value["target_id"]
    import capo_sso_admin.types.target_type

    out["TargetType"] = capo_sso_admin.types.target_type._serialize_aws_json_1_1(
        value["target_type"]
    )
    out["PermissionSetArn"] = value["permission_set_arn"]
    import capo_sso_admin.types.principal_type

    out["PrincipalType"] = capo_sso_admin.types.principal_type._serialize_aws_json_1_1(
        value["principal_type"]
    )
    out["PrincipalId"] = value["principal_id"]
    return out
