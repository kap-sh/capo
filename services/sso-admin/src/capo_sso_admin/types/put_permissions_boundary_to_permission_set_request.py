"""Generated from Smithy shape ``com.amazonaws.ssoadmin#PutPermissionsBoundaryToPermissionSetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.instance_arn
    import capo_sso_admin.types.permission_set_arn
    import capo_sso_admin.types.permissions_boundary


class PutPermissionsBoundaryToPermissionSetRequest(TypedDict, closed=True):
    instance_arn: "capo_sso_admin.types.instance_arn.InstanceArn"
    """<p>The ARN of the IAM Identity Center instance under which the operation will be executed. </p>"""
    permission_set_arn: "capo_sso_admin.types.permission_set_arn.PermissionSetArn"
    """<p>The ARN of the <code>PermissionSet</code>.</p>"""
    permissions_boundary: (
        "capo_sso_admin.types.permissions_boundary.PermissionsBoundary"
    )
    """<p>The permissions boundary that you want to attach to a <code>PermissionSet</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: PutPermissionsBoundaryToPermissionSetRequest,
) -> dict:
    out: dict = {}
    out["InstanceArn"] = value["instance_arn"]
    out["PermissionSetArn"] = value["permission_set_arn"]
    import capo_sso_admin.types.permissions_boundary

    out["PermissionsBoundary"] = (
        capo_sso_admin.types.permissions_boundary._serialize_aws_json_1_1(
            value["permissions_boundary"]
        )
    )
    return out
