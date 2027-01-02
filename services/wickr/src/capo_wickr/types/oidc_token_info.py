"""Generated from Smithy shape ``com.amazonaws.wickr#OidcTokenInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.generic_string


class OidcTokenInfo(TypedDict, closed=True):
    code_verifier: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>Deprecated as part of <code>OidcTokenInfo</code>, which is retained only for backward compatibility. Do not use <code>GetOidcInfo</code> for OIDC token exchange. The PKCE (Proof Key for Code Exchange) code verifier, a cryptographically random string used to enhance security in the OAuth flow.</p>"""
    code_challenge: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>Deprecated as part of <code>OidcTokenInfo</code>, which is retained only for backward compatibility. Do not use <code>GetOidcInfo</code> for OIDC token exchange. The PKCE code challenge, a transformed version of the code verifier sent during the authorization request for verification.</p>"""
    access_token: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>Deprecated as part of <code>OidcTokenInfo</code>, which is retained only for backward compatibility. Do not use <code>GetOidcInfo</code> for OIDC token exchange. The OAuth access token that can be used to access protected resources on behalf of the authenticated user.</p>"""
    id_token: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>Deprecated as part of <code>OidcTokenInfo</code>, which is retained only for backward compatibility. Do not use <code>GetOidcInfo</code> for OIDC token exchange. The OpenID Connect ID token containing user identity information and authentication context as a signed JWT.</p>"""
    refresh_token: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>Deprecated as part of <code>OidcTokenInfo</code>, which is retained only for backward compatibility. Do not use <code>GetOidcInfo</code> for OIDC token exchange. The OAuth refresh token that can be used to obtain new access tokens without requiring the user to re-authenticate.</p>"""
    token_type: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>Deprecated as part of <code>OidcTokenInfo</code>, which is retained only for backward compatibility. Do not use <code>GetOidcInfo</code> for OIDC token exchange. The type of access token issued, typically 'Bearer', which indicates how the token should be used in API requests.</p>"""
    expires_in: NotRequired["int"]
    """<p>Deprecated as part of <code>OidcTokenInfo</code>, which is retained only for backward compatibility. Do not use <code>GetOidcInfo</code> for OIDC token exchange. The lifetime of the access token in seconds, indicating when the token will expire and need to be refreshed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OidcTokenInfo:
    out: OidcTokenInfo = {}  # type: ignore[typeddict-item]
    if data.get("codeVerifier") is not None:
        out["code_verifier"] = data["codeVerifier"]
    if data.get("codeChallenge") is not None:
        out["code_challenge"] = data["codeChallenge"]
    if data.get("accessToken") is not None:
        out["access_token"] = data["accessToken"]
    if data.get("idToken") is not None:
        out["id_token"] = data["idToken"]
    if data.get("refreshToken") is not None:
        out["refresh_token"] = data["refreshToken"]
    if data.get("tokenType") is not None:
        out["token_type"] = data["tokenType"]
    if data.get("expiresIn") is not None:
        out["expires_in"] = data["expiresIn"]
    return out
