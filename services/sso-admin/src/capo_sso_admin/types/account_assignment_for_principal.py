"""Generated from Smithy shape ``com.amazonaws.ssoadmin#AccountAssignmentForPrincipal``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.account_id
    import capo_sso_admin.types.permission_set_arn
    import capo_sso_admin.types.principal_id
    import capo_sso_admin.types.principal_type


class AccountAssignmentForPrincipal(TypedDict, closed=True):
    account_id: NotRequired["capo_sso_admin.types.account_id.AccountId"]
    """<p>The account ID number of the Amazon Web Services account.</p>"""
    permission_set_arn: NotRequired[
        "capo_sso_admin.types.permission_set_arn.PermissionSetArn"
    ]
    """<p>The ARN of the IAM Identity Center permission set assigned to this principal for this Amazon Web Services account.</p>"""
    principal_id: NotRequired["capo_sso_admin.types.principal_id.PrincipalId"]
    """<p>The ID of the principal.</p>"""
    principal_type: NotRequired["capo_sso_admin.types.principal_type.PrincipalType"]
    """<p>The type of the principal.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AccountAssignmentForPrincipal:
    out: AccountAssignmentForPrincipal = {}  # type: ignore[typeddict-item]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("PermissionSetArn") is not None:
        out["permission_set_arn"] = data["PermissionSetArn"]
    if data.get("PrincipalId") is not None:
        out["principal_id"] = data["PrincipalId"]
    if data.get("PrincipalType") is not None:
        import capo_sso_admin.types.principal_type

        out["principal_type"] = (
            capo_sso_admin.types.principal_type._deserialize_aws_json_1_1(
                data["PrincipalType"]
            )
        )
    return out
