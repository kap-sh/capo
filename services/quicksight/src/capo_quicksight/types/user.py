"""Generated from Smithy shape ``com.amazonaws.quicksight#User``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.boolean
    import capo_quicksight.types.identity_type
    import capo_quicksight.types.role_name
    import capo_quicksight.types.string
    import capo_quicksight.types.user_name
    import capo_quicksight.types.user_role


class User(TypedDict, closed=True):
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) for the user.</p>"""
    user_name: NotRequired["capo_quicksight.types.user_name.UserName"]
    """<p>The user's user name. This value is required if you are registering a user that will be managed in Quick Sight. In the output, the value for <code>UserName</code> is <code>N/A</code> when the value for <code>IdentityType</code> is <code>IAM</code> and the corresponding IAM user is deleted.</p>"""
    email: NotRequired["capo_quicksight.types.string.String"]
    """<p>The user's email address.</p>"""
    role: NotRequired["capo_quicksight.types.user_role.UserRole"]
    """<p>The Quick Sight role for the user. The user role can be one of the following:.</p> <ul> <li> <p> <code>READER</code>: A user who has read-only access to dashboards.</p> </li> <li> <p> <code>AUTHOR</code>: A user who can create data sources, datasets, analyses, and dashboards.</p> </li> <li> <p> <code>ADMIN</code>: A user who is an author, who can also manage Amazon Quick Sight settings.</p> </li> <li> <p> <code>READER_PRO</code>: Reader Pro adds Generative BI capabilities to the Reader role. Reader Pros have access to Amazon Q in Quick Sight, can build stories with Amazon Q, and can generate executive summaries from dashboards.</p> </li> <li> <p> <code>AUTHOR_PRO</code>: Author Pro adds Generative BI capabilities to the Author role. Author Pros can author dashboards with natural language with Amazon Q, build stories with Amazon Q, create Topics for Q&A, and generate executive summaries from dashboards.</p> </li> <li> <p> <code>ADMIN_PRO</code>: Admin Pros are Author Pros who can also manage Quick Sight administrative settings. Admin Pro users are billed at Author Pro pricing.</p> </li> <li> <p> <code>RESTRICTED_READER</code>: This role isn't currently available for use.</p> </li> <li> <p> <code>RESTRICTED_AUTHOR</code>: This role isn't currently available for use.</p> </li> </ul>"""
    identity_type: NotRequired["capo_quicksight.types.identity_type.IdentityType"]
    """<p>The type of identity authentication used by the user.</p>"""
    active: "capo_quicksight.types.boolean.Boolean"
    """<p>The active status of user. When you create an Quick Sight user that's not an IAM user or an Active Directory user, that user is inactive until they sign in and provide a password.</p>"""
    principal_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The principal ID of the user.</p>"""
    custom_permissions_name: NotRequired["capo_quicksight.types.role_name.RoleName"]
    """<p>The custom permissions profile associated with this user.</p>"""
    external_login_federation_provider_type: NotRequired[
        "capo_quicksight.types.string.String"
    ]
    """<p>The type of supported external login provider that provides identity to let the user federate into Quick Sight with an associated IAM role. The type can be one of the following.</p> <ul> <li> <p> <code>COGNITO</code>: Amazon Cognito. The provider URL is cognito-identity.amazonaws.com.</p> </li> <li> <p> <code>CUSTOM_OIDC</code>: Custom OpenID Connect (OIDC) provider.</p> </li> </ul>"""
    external_login_federation_provider_url: NotRequired[
        "capo_quicksight.types.string.String"
    ]
    """<p>The URL of the external login provider.</p>"""
    external_login_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The identity ID for the user in the external login provider.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> User:
    out: User = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("UserName") is not None:
        out["user_name"] = data["UserName"]
    if data.get("Email") is not None:
        out["email"] = data["Email"]
    if data.get("Role") is not None:
        import capo_quicksight.types.user_role

        out["role"] = capo_quicksight.types.user_role._deserialize_json(data["Role"])
    if data.get("IdentityType") is not None:
        import capo_quicksight.types.identity_type

        out["identity_type"] = capo_quicksight.types.identity_type._deserialize_json(
            data["IdentityType"]
        )
    if data.get("Active") is not None:
        out["active"] = data["Active"]
    else:
        out["active"] = False
    if data.get("PrincipalId") is not None:
        out["principal_id"] = data["PrincipalId"]
    if data.get("CustomPermissionsName") is not None:
        out["custom_permissions_name"] = data["CustomPermissionsName"]
    if data.get("ExternalLoginFederationProviderType") is not None:
        out["external_login_federation_provider_type"] = data[
            "ExternalLoginFederationProviderType"
        ]
    if data.get("ExternalLoginFederationProviderUrl") is not None:
        out["external_login_federation_provider_url"] = data[
            "ExternalLoginFederationProviderUrl"
        ]
    if data.get("ExternalLoginId") is not None:
        out["external_login_id"] = data["ExternalLoginId"]
    return out
