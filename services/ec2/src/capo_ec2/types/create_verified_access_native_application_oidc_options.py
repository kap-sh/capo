"""Generated from Smithy shape ``com.amazonaws.ec2#CreateVerifiedAccessNativeApplicationOidcOptions``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.client_secret_type
    import capo_ec2.types.string


class CreateVerifiedAccessNativeApplicationOidcOptions(TypedDict, closed=True):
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
    client_secret: NotRequired["capo_ec2.types.client_secret_type.ClientSecretType"]
    """<p>The OAuth 2.0 client secret.</p>"""
    scope: NotRequired["capo_ec2.types.string.String"]
    """<p>The set of user claims to be requested from the IdP.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CreateVerifiedAccessNativeApplicationOidcOptions,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "public_signing_key_endpoint" in value:
        pairs.append(
            (
                f"{key_prefix}PublicSigningKeyEndpoint",
                str(value["public_signing_key_endpoint"]),
            )
        )
    if "issuer" in value:
        pairs.append((f"{key_prefix}Issuer", str(value["issuer"])))
    if "authorization_endpoint" in value:
        pairs.append(
            (f"{key_prefix}AuthorizationEndpoint", str(value["authorization_endpoint"]))
        )
    if "token_endpoint" in value:
        pairs.append((f"{key_prefix}TokenEndpoint", str(value["token_endpoint"])))
    if "user_info_endpoint" in value:
        pairs.append(
            (f"{key_prefix}UserInfoEndpoint", str(value["user_info_endpoint"]))
        )
    if "client_id" in value:
        pairs.append((f"{key_prefix}ClientId", str(value["client_id"])))
    if "client_secret" in value:
        pairs.append((f"{key_prefix}ClientSecret", str(value["client_secret"])))
    if "scope" in value:
        pairs.append((f"{key_prefix}Scope", str(value["scope"])))


def _redact_sensitive(
    value: CreateVerifiedAccessNativeApplicationOidcOptions,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "client_secret" in value:
        out["client_secret"] = "*** Sensitive Data Redacted ***"
    return out
