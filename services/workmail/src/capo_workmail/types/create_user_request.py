"""Generated from Smithy shape ``com.amazonaws.workmail#CreateUserRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.boolean
    import capo_workmail.types.identity_provider_user_id
    import capo_workmail.types.organization_id
    import capo_workmail.types.password
    import capo_workmail.types.user_attribute
    import capo_workmail.types.user_name
    import capo_workmail.types.user_role


class CreateUserRequest(TypedDict, closed=True):
    organization_id: "capo_workmail.types.organization_id.OrganizationId"
    """<p>The identifier of the organization for which the user is created.</p>"""
    name: "capo_workmail.types.user_name.UserName"
    """<p>The name for the new user. WorkMail directory user names have a maximum length of 64. All others have a maximum length of 20.</p>"""
    display_name: "capo_workmail.types.user_attribute.UserAttribute"
    """<p>The display name for the new user.</p>"""
    password: NotRequired["capo_workmail.types.password.Password"]
    """<p>The password for the new user.</p>"""
    role: NotRequired["capo_workmail.types.user_role.UserRole"]
    """<p>The role of the new user.</p> <p>You cannot pass <i>SYSTEM_USER</i> or <i>RESOURCE</i> role in a single request. When a user role is not selected, the default role of <i>USER</i> is selected.</p>"""
    first_name: NotRequired["capo_workmail.types.user_attribute.UserAttribute"]
    """<p>The first name of the new user.</p>"""
    last_name: NotRequired["capo_workmail.types.user_attribute.UserAttribute"]
    """<p>The last name of the new user. </p>"""
    hidden_from_global_address_list: NotRequired["capo_workmail.types.boolean.Boolean"]
    """<p>If this parameter is enabled, the user will be hidden from the address book.</p>"""
    identity_provider_user_id: NotRequired[
        "capo_workmail.types.identity_provider_user_id.IdentityProviderUserId"
    ]
    """<p>User ID from the IAM Identity Center. If this parameter is empty it will be updated automatically when the user logs in for the first time to the mailbox associated with WorkMail.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateUserRequest) -> dict:
    out: dict = {}
    out["OrganizationId"] = value["organization_id"]
    out["Name"] = value["name"]
    out["DisplayName"] = value["display_name"]
    if "password" in value:
        out["Password"] = value["password"]
    if "role" in value:
        import capo_workmail.types.user_role

        out["Role"] = capo_workmail.types.user_role._serialize_aws_json_1_1(
            value["role"]
        )
    if "first_name" in value:
        out["FirstName"] = value["first_name"]
    if "last_name" in value:
        out["LastName"] = value["last_name"]
    if "hidden_from_global_address_list" in value:
        out["HiddenFromGlobalAddressList"] = value["hidden_from_global_address_list"]
    if "identity_provider_user_id" in value:
        out["IdentityProviderUserId"] = value["identity_provider_user_id"]
    return out


def _redact_sensitive(value: CreateUserRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "display_name" in value:
        out["display_name"] = "*** Sensitive Data Redacted ***"
    if "password" in value:
        out["password"] = "*** Sensitive Data Redacted ***"
    if "first_name" in value:
        out["first_name"] = "*** Sensitive Data Redacted ***"
    if "last_name" in value:
        out["last_name"] = "*** Sensitive Data Redacted ***"
    return out
