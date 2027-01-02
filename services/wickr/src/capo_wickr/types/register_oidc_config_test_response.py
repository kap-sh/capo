"""Generated from Smithy shape ``com.amazonaws.wickr#RegisterOidcConfigTestResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.generic_string
    import capo_wickr.types.string_list


class RegisterOidcConfigTestResponse(TypedDict, closed=True):
    token_endpoint: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The token endpoint URL discovered from the OIDC provider.</p>"""
    userinfo_endpoint: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The user info endpoint URL discovered from the OIDC provider.</p>"""
    response_types_supported: NotRequired["capo_wickr.types.string_list.StringList"]
    """<p>The OAuth response types supported by the OIDC provider.</p>"""
    scopes_supported: NotRequired["capo_wickr.types.string_list.StringList"]
    """<p>The OAuth scopes supported by the OIDC provider.</p>"""
    issuer: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The issuer URL confirmed by the OIDC provider.</p>"""
    authorization_endpoint: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The authorization endpoint URL discovered from the OIDC provider.</p>"""
    end_session_endpoint: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The end session endpoint URL for logging out users from the OIDC provider.</p>"""
    logout_endpoint: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The logout endpoint URL for terminating user sessions.</p>"""
    grant_types_supported: NotRequired["capo_wickr.types.string_list.StringList"]
    """<p>The OAuth grant types supported by the OIDC provider.</p>"""
    revocation_endpoint: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The token revocation endpoint URL for invalidating tokens.</p>"""
    token_endpoint_auth_methods_supported: NotRequired[
        "capo_wickr.types.string_list.StringList"
    ]
    """<p>The authentication methods supported by the token endpoint.</p>"""
    microsoft_multi_refresh_token: NotRequired["bool"]
    """<p>Indicates whether the provider supports Microsoft multi-refresh tokens.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RegisterOidcConfigTestResponse:
    out: RegisterOidcConfigTestResponse = {}  # type: ignore[typeddict-item]
    if data.get("tokenEndpoint") is not None:
        out["token_endpoint"] = data["tokenEndpoint"]
    if data.get("userinfoEndpoint") is not None:
        out["userinfo_endpoint"] = data["userinfoEndpoint"]
    if data.get("responseTypesSupported") is not None:
        import capo_wickr.types.string_list

        out["response_types_supported"] = (
            capo_wickr.types.string_list._deserialize_json(
                data["responseTypesSupported"]
            )
        )
    if data.get("scopesSupported") is not None:
        import capo_wickr.types.string_list

        out["scopes_supported"] = capo_wickr.types.string_list._deserialize_json(
            data["scopesSupported"]
        )
    if data.get("issuer") is not None:
        out["issuer"] = data["issuer"]
    if data.get("authorizationEndpoint") is not None:
        out["authorization_endpoint"] = data["authorizationEndpoint"]
    if data.get("endSessionEndpoint") is not None:
        out["end_session_endpoint"] = data["endSessionEndpoint"]
    if data.get("logoutEndpoint") is not None:
        out["logout_endpoint"] = data["logoutEndpoint"]
    if data.get("grantTypesSupported") is not None:
        import capo_wickr.types.string_list

        out["grant_types_supported"] = capo_wickr.types.string_list._deserialize_json(
            data["grantTypesSupported"]
        )
    if data.get("revocationEndpoint") is not None:
        out["revocation_endpoint"] = data["revocationEndpoint"]
    if data.get("tokenEndpointAuthMethodsSupported") is not None:
        import capo_wickr.types.string_list

        out["token_endpoint_auth_methods_supported"] = (
            capo_wickr.types.string_list._deserialize_json(
                data["tokenEndpointAuthMethodsSupported"]
            )
        )
    if data.get("microsoftMultiRefreshToken") is not None:
        out["microsoft_multi_refresh_token"] = data["microsoftMultiRefreshToken"]
    return out
