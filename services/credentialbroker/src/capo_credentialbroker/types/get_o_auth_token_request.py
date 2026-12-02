"""Generated from Smithy shape ``com.amazonaws.credentialbroker#GetOAuthTokenRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker.types.audiences
    import capo_credentialbroker.types.credential_provider_arn
    import capo_credentialbroker.types.custom_parameters
    import capo_credentialbroker.types.grant_type
    import capo_credentialbroker.types.resources
    import capo_credentialbroker.types.scopes
    import capo_credentialbroker.types.session_uri


class GetOAuthTokenRequest(TypedDict, closed=True):
    credential_provider_arn: (
        "capo_credentialbroker.types.credential_provider_arn.CredentialProviderArn"
    )
    """<p>Amazon Resource Name of the credential provider to obtain the token from. The provider must be an OAuth provider and must be READY.</p>"""
    grant_type: "capo_credentialbroker.types.grant_type.GrantType"
    """<p>How the token is obtained. Must be one of the grant types the provider allows; a grant the provider does not allow is rejected.</p>"""
    scopes: NotRequired["capo_credentialbroker.types.scopes.Scopes"]
    """<p>The OAuth scopes to request from the authorization server.</p>"""
    resources: NotRequired["capo_credentialbroker.types.resources.Resources"]
    """<p>Resource indicators (RFC 8707) naming the APIs this token is for. Omit unless the authorization server requires them.</p>"""
    audiences: NotRequired["capo_credentialbroker.types.audiences.Audiences"]
    """<p>Audience values (RFC 8693) naming the intended recipients of this token. Omit unless the authorization server requires them.</p>"""
    custom_parameters: NotRequired[
        "capo_credentialbroker.types.custom_parameters.CustomParameters"
    ]
    """<p>Extra parameters to include in the request to the authorization server, for vendor extensions. Added to the standard OAuth parameters; they never override them.</p>"""
    force_authentication: NotRequired["bool"]
    """<p>Request a new token from the authorization server even when the broker already holds a valid one for this provider. Defaults to false, which returns the held token when one is available.</p>"""
    session_uri: NotRequired["capo_credentialbroker.types.session_uri.SessionUri"]
    """<p>Return the token obtained for a consent session that a user has already completed. Supply the handle returned when the session was started.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetOAuthTokenRequest) -> dict:
    out: dict = {}
    out["credentialProviderArn"] = value["credential_provider_arn"]
    import capo_credentialbroker.types.grant_type

    out["grantType"] = capo_credentialbroker.types.grant_type.serialize_json(
        value["grant_type"]
    )
    if "scopes" in value:
        import capo_credentialbroker.types.scopes

        out["scopes"] = capo_credentialbroker.types.scopes.serialize_json(
            value["scopes"]
        )
    if "resources" in value:
        import capo_credentialbroker.types.resources

        out["resources"] = capo_credentialbroker.types.resources.serialize_json(
            value["resources"]
        )
    if "audiences" in value:
        import capo_credentialbroker.types.audiences

        out["audiences"] = capo_credentialbroker.types.audiences.serialize_json(
            value["audiences"]
        )
    if "custom_parameters" in value:
        import capo_credentialbroker.types.custom_parameters

        out["customParameters"] = (
            capo_credentialbroker.types.custom_parameters.serialize_json(
                value["custom_parameters"]
            )
        )
    if "force_authentication" in value:
        out["forceAuthentication"] = value["force_authentication"]
    if "session_uri" in value:
        out["sessionUri"] = value["session_uri"]
    return out


def deserialize_json(data: dict) -> GetOAuthTokenRequest:
    out: GetOAuthTokenRequest = {}  # type: ignore[typeddict-item]
    if data.get("credentialProviderArn") is not None:
        out["credential_provider_arn"] = data["credentialProviderArn"]
    else:
        out["credential_provider_arn"] = ""
    if data.get("grantType") is not None:
        import capo_credentialbroker.types.grant_type

        out["grant_type"] = capo_credentialbroker.types.grant_type.deserialize_json(
            data["grantType"]
        )
    else:
        import typing

        out["grant_type"] = typing.cast(
            "capo_credentialbroker.types.grant_type.GrantType", ""
        )
    if data.get("scopes") is not None:
        import capo_credentialbroker.types.scopes

        out["scopes"] = capo_credentialbroker.types.scopes.deserialize_json(
            data["scopes"]
        )
    if data.get("resources") is not None:
        import capo_credentialbroker.types.resources

        out["resources"] = capo_credentialbroker.types.resources.deserialize_json(
            data["resources"]
        )
    if data.get("audiences") is not None:
        import capo_credentialbroker.types.audiences

        out["audiences"] = capo_credentialbroker.types.audiences.deserialize_json(
            data["audiences"]
        )
    if data.get("customParameters") is not None:
        import capo_credentialbroker.types.custom_parameters

        out["custom_parameters"] = (
            capo_credentialbroker.types.custom_parameters.deserialize_json(
                data["customParameters"]
            )
        )
    if data.get("forceAuthentication") is not None:
        out["force_authentication"] = data["forceAuthentication"]
    if data.get("sessionUri") is not None:
        out["session_uri"] = data["sessionUri"]
    return out


def redact_sensitive(value: GetOAuthTokenRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "custom_parameters" in value:
        import capo_credentialbroker.types.custom_parameters

        out["custom_parameters"] = (
            capo_credentialbroker.types.custom_parameters.redact_sensitive(
                value["custom_parameters"]
            )
        )
    return out
