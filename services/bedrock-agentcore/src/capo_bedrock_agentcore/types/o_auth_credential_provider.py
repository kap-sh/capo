"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#OAuthCredentialProvider``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.o_auth_credential_provider_arn
    import capo_bedrock_agentcore.types.o_auth_custom_parameters
    import capo_bedrock_agentcore.types.o_auth_default_return_url
    import capo_bedrock_agentcore.types.o_auth_enable_scope_discovery
    import capo_bedrock_agentcore.types.o_auth_grant_type
    import capo_bedrock_agentcore.types.o_auth_scopes


class OAuthCredentialProvider(TypedDict, closed=True):
    provider_arn: "capo_bedrock_agentcore.types.o_auth_credential_provider_arn.OAuthCredentialProviderArn"
    """<p>The ARN of the OAuth 2.0 credential provider in AgentCore Identity.</p>"""
    scopes: "capo_bedrock_agentcore.types.o_auth_scopes.OAuthScopes"
    """<p>The OAuth 2.0 scopes to request when obtaining an access token.</p>"""
    custom_parameters: NotRequired[
        "capo_bedrock_agentcore.types.o_auth_custom_parameters.OAuthCustomParameters"
    ]
    """<p>Additional custom parameters to include in the OAuth 2.0 token request.</p>"""
    grant_type: "capo_bedrock_agentcore.types.o_auth_grant_type.OAuthGrantType"
    """<p>The OAuth 2.0 grant type to use for authentication.</p>"""
    default_return_url: NotRequired[
        "capo_bedrock_agentcore.types.o_auth_default_return_url.OAuthDefaultReturnUrl"
    ]
    """<p>The default return URL for the OAuth 2.0 authorization flow.</p>"""
    enable_scope_discovery: NotRequired[
        "capo_bedrock_agentcore.types.o_auth_enable_scope_discovery.OAuthEnableScopeDiscovery"
    ]
    """<p>Scope discovery is not supported for outbound authentication from a harness to an AgentCore Gateway.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OAuthCredentialProvider) -> dict:
    out: dict = {}
    out["providerArn"] = value["provider_arn"]
    import capo_bedrock_agentcore.types.o_auth_scopes

    out["scopes"] = capo_bedrock_agentcore.types.o_auth_scopes._serialize_json(
        value["scopes"]
    )
    if "custom_parameters" in value:
        import capo_bedrock_agentcore.types.o_auth_custom_parameters

        out["customParameters"] = (
            capo_bedrock_agentcore.types.o_auth_custom_parameters._serialize_json(
                value["custom_parameters"]
            )
        )
    import capo_bedrock_agentcore.types.o_auth_grant_type

    out["grantType"] = capo_bedrock_agentcore.types.o_auth_grant_type._serialize_json(
        value.get("grant_type", "CLIENT_CREDENTIALS")
    )
    if "default_return_url" in value:
        out["defaultReturnUrl"] = value["default_return_url"]
    if "enable_scope_discovery" in value:
        out["enableScopeDiscovery"] = value["enable_scope_discovery"]
    return out


def _redact_sensitive(value: OAuthCredentialProvider) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "custom_parameters" in value:
        import capo_bedrock_agentcore.types.o_auth_custom_parameters

        out["custom_parameters"] = (
            capo_bedrock_agentcore.types.o_auth_custom_parameters._redact_sensitive(
                value["custom_parameters"]
            )
        )
    return out
