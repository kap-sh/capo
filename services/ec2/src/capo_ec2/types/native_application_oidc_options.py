"""Generated from Smithy shape ``com.amazonaws.ec2#NativeApplicationOidcOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string


class NativeApplicationOidcOptions(TypedDict, closed=True):
    public_signing_key_endpoint: NotRequired["capo_ec2.types.string.String"]
    """<p>The public signing key endpoint.</p>"""
    issuer: NotRequired["capo_ec2.types.string.String"]
    """<p>The OIDC issuer identifier of the IdP.</p>"""
    authorization_endpoint: NotRequired["capo_ec2.types.string.String"]
    """<p>The authorization endpoint of the IdP.</p>"""
    token_endpoint: NotRequired["capo_ec2.types.string.String"]
    """<p>The token endpoint of the IdP.</p>"""
    user_info_endpoint: NotRequired["capo_ec2.types.string.String"]
    """<p>The user info endpoint of the IdP.</p>"""
    client_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The OAuth 2.0 client identifier.</p>"""
    scope: NotRequired["capo_ec2.types.string.String"]
    """<p>The set of user claims to be requested from the IdP.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> NativeApplicationOidcOptions:
    out: NativeApplicationOidcOptions = {}  # type: ignore[typeddict-item]
    child_public_signing_key_endpoint = el.find("publicSigningKeyEndpoint")
    if child_public_signing_key_endpoint is not None:
        out["public_signing_key_endpoint"] = str(
            child_public_signing_key_endpoint.text or ""
        )
    child_issuer = el.find("issuer")
    if child_issuer is not None:
        out["issuer"] = str(child_issuer.text or "")
    child_authorization_endpoint = el.find("authorizationEndpoint")
    if child_authorization_endpoint is not None:
        out["authorization_endpoint"] = str(child_authorization_endpoint.text or "")
    child_token_endpoint = el.find("tokenEndpoint")
    if child_token_endpoint is not None:
        out["token_endpoint"] = str(child_token_endpoint.text or "")
    child_user_info_endpoint = el.find("userInfoEndpoint")
    if child_user_info_endpoint is not None:
        out["user_info_endpoint"] = str(child_user_info_endpoint.text or "")
    child_client_id = el.find("clientId")
    if child_client_id is not None:
        out["client_id"] = str(child_client_id.text or "")
    child_scope = el.find("scope")
    if child_scope is not None:
        out["scope"] = str(child_scope.text or "")
    return out
