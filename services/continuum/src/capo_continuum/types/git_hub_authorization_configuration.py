"""Generated from Smithy shape ``com.amazonaws.continuum#GitHubAuthorizationConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.authorization_code
    import capo_continuum.types.o_auth_state
    import capo_continuum.types.redirect_url


class GitHubAuthorizationConfiguration(TypedDict, closed=True):
    authorization_code: "capo_continuum.types.authorization_code.AuthorizationCode"
    """<p>OAuth authorization code returned by GitHub after the user authorizes the application.</p>"""
    state: "capo_continuum.types.o_auth_state.OAuthState"
    """<p>Opaque <code>state</code> echoed back by GitHub in its OAuth callback. Must match the state that StartIntegrationAuthorization returned to the same AWS account; the authorization request must have sent that call's codeChallenge. The state can be redeemed once.</p>"""
    redirect_url: NotRequired["capo_continuum.types.redirect_url.RedirectUrl"]
    """<p>Optional redirect URL used to obtain the authorization code. Must match one of the redirect URLs registered on the GitHub App. If omitted, the App's default redirect URL is used. Not stored or returned.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GitHubAuthorizationConfiguration) -> dict:
    out: dict = {}
    out["authorizationCode"] = value["authorization_code"]
    out["state"] = value["state"]
    if "redirect_url" in value:
        out["redirectUrl"] = value["redirect_url"]
    return out


def _redact_sensitive(value: GitHubAuthorizationConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "authorization_code" in value:
        out["authorization_code"] = "*** Sensitive Data Redacted ***"
    if "state" in value:
        out["state"] = "*** Sensitive Data Redacted ***"
    if "redirect_url" in value:
        out["redirect_url"] = "*** Sensitive Data Redacted ***"
    return out
