"""Generated from Smithy shape ``com.amazonaws.credentialbroker#StartOAuthSessionRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker.types.audiences
    import capo_credentialbroker.types.credential_provider_arn
    import capo_credentialbroker.types.custom_parameters
    import capo_credentialbroker.types.custom_state
    import capo_credentialbroker.types.resources
    import capo_credentialbroker.types.scopes
    import capo_credentialbroker.types.session_binding_url


class StartOAuthSessionRequest(TypedDict, closed=True):
    credential_provider_arn: (
        "capo_credentialbroker.types.credential_provider_arn.CredentialProviderArn"
    )
    """<p>Amazon Resource Name of the credential provider the user is granting consent for.</p>"""
    scopes: NotRequired["capo_credentialbroker.types.scopes.Scopes"]
    """<p>The OAuth scopes to request from the authorization server.</p>"""
    session_binding_url: (
        "capo_credentialbroker.types.session_binding_url.SessionBindingUrl"
    )
    """<p>The URL the end user's browser is returned to once they have responded to the consent prompt. Must match one of the session-binding URLs allowed on the provider.</p>"""
    resources: NotRequired["capo_credentialbroker.types.resources.Resources"]
    """<p>Resource indicators (RFC 8707) naming the APIs this token is for. Omit unless the authorization server requires them.</p>"""
    audiences: NotRequired["capo_credentialbroker.types.audiences.Audiences"]
    """<p>Audience values (RFC 8693) naming the intended recipients of this token. Omit unless the authorization server requires them.</p>"""
    custom_parameters: NotRequired[
        "capo_credentialbroker.types.custom_parameters.CustomParameters"
    ]
    """<p>Extra parameters to include in the request to the authorization server, for vendor extensions. Added to the standard OAuth parameters; they never override them.</p>"""
    custom_state: NotRequired["capo_credentialbroker.types.custom_state.CustomState"]
    """<p>An opaque string of your own that is sent back to your session-binding URL unchanged. Use it to tie the response to the request you issued, so your handler can reject a response it did not initiate.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: StartOAuthSessionRequest) -> dict:
    out: dict = {}
    out["credentialProviderArn"] = value["credential_provider_arn"]
    if "scopes" in value:
        import capo_credentialbroker.types.scopes

        out["scopes"] = capo_credentialbroker.types.scopes.serialize_json(
            value["scopes"]
        )
    out["sessionBindingUrl"] = value["session_binding_url"]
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
    if "custom_state" in value:
        out["customState"] = value["custom_state"]
    return out


def deserialize_json(data: dict) -> StartOAuthSessionRequest:
    out: StartOAuthSessionRequest = {}  # type: ignore[typeddict-item]
    if data.get("credentialProviderArn") is not None:
        out["credential_provider_arn"] = data["credentialProviderArn"]
    else:
        out["credential_provider_arn"] = ""
    if data.get("scopes") is not None:
        import capo_credentialbroker.types.scopes

        out["scopes"] = capo_credentialbroker.types.scopes.deserialize_json(
            data["scopes"]
        )
    if data.get("sessionBindingUrl") is not None:
        out["session_binding_url"] = data["sessionBindingUrl"]
    else:
        out["session_binding_url"] = ""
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
    if data.get("customState") is not None:
        out["custom_state"] = data["customState"]
    return out


def redact_sensitive(value: StartOAuthSessionRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "custom_parameters" in value:
        import capo_credentialbroker.types.custom_parameters

        out["custom_parameters"] = (
            capo_credentialbroker.types.custom_parameters.redact_sensitive(
                value["custom_parameters"]
            )
        )
    if "custom_state" in value:
        out["custom_state"] = "*** Sensitive Data Redacted ***"
    return out
