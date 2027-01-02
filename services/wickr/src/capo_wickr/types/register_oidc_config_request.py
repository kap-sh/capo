"""Generated from Smithy shape ``com.amazonaws.wickr#RegisterOidcConfigRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.generic_string
    import capo_wickr.types.network_id
    import capo_wickr.types.sensitive_string


class RegisterOidcConfigRequest(TypedDict, closed=True):
    network_id: "capo_wickr.types.network_id.NetworkId"
    """<p>The ID of the Wickr network for which OIDC will be configured.</p>"""
    company_id: "capo_wickr.types.generic_string.GenericString"
    """<p>Custom identifier your end users will use to sign in with SSO.</p>"""
    custom_username: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>A custom field mapping to extract the username from the OIDC token (optional). </p> <note> <p>The customUsername is only required if you use something other than email as the username field.</p> </note>"""
    extra_auth_params: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>Additional authentication parameters to include in the OIDC flow (optional).</p>"""
    issuer: "capo_wickr.types.generic_string.GenericString"
    """<p>The issuer URL of the OIDC provider (e.g., 'https://login.example.com').</p>"""
    scopes: "capo_wickr.types.generic_string.GenericString"
    """<p>The OAuth scopes to request from the OIDC provider (e.g., 'openid profile email').</p>"""
    secret: NotRequired["capo_wickr.types.sensitive_string.SensitiveString"]
    """<p>The client secret for authenticating with the OIDC provider (optional).</p>"""
    sso_token_buffer_minutes: NotRequired["int"]
    """<p>The buffer time in minutes before the SSO token expires to refresh it (optional).</p>"""
    user_id: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>Unique identifier provided by your identity provider to authenticate the access request. Also referred to as clientID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RegisterOidcConfigRequest) -> dict:
    out: dict = {}
    out["companyId"] = value["company_id"]
    if "custom_username" in value:
        out["customUsername"] = value["custom_username"]
    if "extra_auth_params" in value:
        out["extraAuthParams"] = value["extra_auth_params"]
    out["issuer"] = value["issuer"]
    out["scopes"] = value["scopes"]
    if "secret" in value:
        out["secret"] = value["secret"]
    if "sso_token_buffer_minutes" in value:
        out["ssoTokenBufferMinutes"] = value["sso_token_buffer_minutes"]
    if "user_id" in value:
        out["userId"] = value["user_id"]
    return out


def _redact_sensitive(value: RegisterOidcConfigRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "secret" in value:
        out["secret"] = "*** Sensitive Data Redacted ***"
    return out
