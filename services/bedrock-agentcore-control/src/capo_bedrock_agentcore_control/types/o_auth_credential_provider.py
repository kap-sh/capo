"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#OAuthCredentialProvider``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.o_auth_credential_provider_arn
    import capo_bedrock_agentcore_control.types.o_auth_custom_parameters
    import capo_bedrock_agentcore_control.types.o_auth_default_return_url
    import capo_bedrock_agentcore_control.types.o_auth_enable_scope_discovery
    import capo_bedrock_agentcore_control.types.o_auth_grant_type
    import capo_bedrock_agentcore_control.types.o_auth_scopes


class OAuthCredentialProvider(TypedDict, closed=True):
    provider_arn: "capo_bedrock_agentcore_control.types.o_auth_credential_provider_arn.OAuthCredentialProviderArn"
    """<p>The Amazon Resource Name (ARN) of the OAuth credential provider. This ARN identifies the provider in Amazon Web Services.</p>"""
    scopes: "capo_bedrock_agentcore_control.types.o_auth_scopes.OAuthScopes"
    """<p>The OAuth scopes for the credential provider. These scopes define the level of access requested from the OAuth provider.</p>"""
    custom_parameters: NotRequired[
        "capo_bedrock_agentcore_control.types.o_auth_custom_parameters.OAuthCustomParameters"
    ]
    """<p>The custom parameters for the OAuth credential provider. These parameters provide additional configuration for the OAuth authentication process.</p>"""
    grant_type: "capo_bedrock_agentcore_control.types.o_auth_grant_type.OAuthGrantType"
    """<p>Specifies the kind of credentials to use for authorization:</p> <ul> <li> <p> <code>CLIENT_CREDENTIALS</code> - Authorization with a client ID and secret.</p> </li> <li> <p> <code>AUTHORIZATION_CODE</code> - Authorization with a token that is specific to an individual end user.</p> </li> <li> <p> <code>TOKEN_EXCHANGE</code> - Authorization using on-behalf-of token exchange. An inbound user token is exchanged for a downstream access token scoped to the target audience.</p> </li> </ul>"""
    default_return_url: NotRequired[
        "capo_bedrock_agentcore_control.types.o_auth_default_return_url.OAuthDefaultReturnUrl"
    ]
    """<p>The URL where the end user's browser is redirected after obtaining the authorization code. Generally points to the customer's application.</p>"""
    enable_scope_discovery: NotRequired[
        "capo_bedrock_agentcore_control.types.o_auth_enable_scope_discovery.OAuthEnableScopeDiscovery"
    ]
    """<p>Specifies whether the gateway discovers the OAuth scopes that an MCP server target requires. When set to <code>true</code>, the gateway sends unauthenticated requests to the MCP server before it requests an access token. It adds the scopes from the <code>WWW-Authenticate</code> header of each <code>401</code> response to the scopes in <code>scopes</code>. When set to <code>false</code> or omitted, the gateway uses only the scopes in <code>scopes</code>. This setting has no effect on other target types.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OAuthCredentialProvider) -> dict:
    out: dict = {}
    out["providerArn"] = value["provider_arn"]
    import capo_bedrock_agentcore_control.types.o_auth_scopes

    out["scopes"] = capo_bedrock_agentcore_control.types.o_auth_scopes._serialize_json(
        value["scopes"]
    )
    if "custom_parameters" in value:
        import capo_bedrock_agentcore_control.types.o_auth_custom_parameters

        out["customParameters"] = (
            capo_bedrock_agentcore_control.types.o_auth_custom_parameters._serialize_json(
                value["custom_parameters"]
            )
        )
    import capo_bedrock_agentcore_control.types.o_auth_grant_type

    out["grantType"] = (
        capo_bedrock_agentcore_control.types.o_auth_grant_type._serialize_json(
            value.get("grant_type", "CLIENT_CREDENTIALS")
        )
    )
    if "default_return_url" in value:
        out["defaultReturnUrl"] = value["default_return_url"]
    if "enable_scope_discovery" in value:
        out["enableScopeDiscovery"] = value["enable_scope_discovery"]
    return out


def _deserialize_json(data: dict) -> OAuthCredentialProvider:
    out: OAuthCredentialProvider = {}  # type: ignore[typeddict-item]
    if data.get("providerArn") is not None:
        out["provider_arn"] = data["providerArn"]
    else:
        out["provider_arn"] = ""
    if data.get("scopes") is not None:
        import capo_bedrock_agentcore_control.types.o_auth_scopes

        out["scopes"] = (
            capo_bedrock_agentcore_control.types.o_auth_scopes._deserialize_json(
                data["scopes"]
            )
        )
    else:
        out["scopes"] = []
    if data.get("customParameters") is not None:
        import capo_bedrock_agentcore_control.types.o_auth_custom_parameters

        out["custom_parameters"] = (
            capo_bedrock_agentcore_control.types.o_auth_custom_parameters._deserialize_json(
                data["customParameters"]
            )
        )
    if data.get("grantType") is not None:
        import capo_bedrock_agentcore_control.types.o_auth_grant_type

        out["grant_type"] = (
            capo_bedrock_agentcore_control.types.o_auth_grant_type._deserialize_json(
                data["grantType"]
            )
        )
    else:
        out["grant_type"] = "CLIENT_CREDENTIALS"
    if data.get("defaultReturnUrl") is not None:
        out["default_return_url"] = data["defaultReturnUrl"]
    if data.get("enableScopeDiscovery") is not None:
        out["enable_scope_discovery"] = data["enableScopeDiscovery"]
    return out


def _redact_sensitive(value: OAuthCredentialProvider) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "custom_parameters" in value:
        import capo_bedrock_agentcore_control.types.o_auth_custom_parameters

        out["custom_parameters"] = (
            capo_bedrock_agentcore_control.types.o_auth_custom_parameters._redact_sensitive(
                value["custom_parameters"]
            )
        )
    return out
