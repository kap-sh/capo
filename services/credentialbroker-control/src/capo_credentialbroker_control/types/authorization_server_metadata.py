"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#AuthorizationServerMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.authorization_server_url


class AuthorizationServerMetadata(TypedDict, closed=True):
    issuer: "capo_credentialbroker_control.types.authorization_server_url.AuthorizationServerUrl"
    """<p>Identifier the authorization server uses for itself, as it appears in the tokens it issues.</p>"""
    token_endpoint: "capo_credentialbroker_control.types.authorization_server_url.AuthorizationServerUrl"
    """<p>An HTTPS URL identifying or exposed by an authorization server, its issuer identifier, its authorization endpoint, or its token endpoint.</p>"""
    authorization_endpoint: NotRequired[
        "capo_credentialbroker_control.types.authorization_server_url.AuthorizationServerUrl"
    ]
    """<p>Where the end user is sent to grant consent. Required in practice for a provider using AUTHORIZATION_CODE, which has no other source for it; a provider that resolves its endpoints from discoveryUrl instead takes it from the discovery document. Optional so the grants that never redirect a browser need not supply one.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AuthorizationServerMetadata) -> dict:
    out: dict = {}
    out["issuer"] = value["issuer"]
    out["tokenEndpoint"] = value["token_endpoint"]
    if "authorization_endpoint" in value:
        out["authorizationEndpoint"] = value["authorization_endpoint"]
    return out


def _deserialize_json(data: dict) -> AuthorizationServerMetadata:
    out: AuthorizationServerMetadata = {}  # type: ignore[typeddict-item]
    if data.get("issuer") is not None:
        out["issuer"] = data["issuer"]
    else:
        out["issuer"] = ""
    if data.get("tokenEndpoint") is not None:
        out["token_endpoint"] = data["tokenEndpoint"]
    else:
        out["token_endpoint"] = ""
    if data.get("authorizationEndpoint") is not None:
        out["authorization_endpoint"] = data["authorizationEndpoint"]
    return out
