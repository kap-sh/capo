"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#RegistryRecordOAuthCredentialProvider``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.credential_provider_arn
    import capo_agent_registry_control.types.custom_parameter_map
    import capo_agent_registry_control.types.o_auth_return_url
    import capo_agent_registry_control.types.registry_record_o_auth_grant_type
    import capo_agent_registry_control.types.scope_list


class RegistryRecordOAuthCredentialProvider(TypedDict, closed=True):
    provider_arn: "capo_agent_registry_control.types.credential_provider_arn.CredentialProviderArn"
    """<p>The Amazon Resource Name (ARN) of the OAuth 2.0 credential provider resource in Amazon Bedrock AgentCore Identity.</p>"""
    grant_type: NotRequired[
        "capo_agent_registry_control.types.registry_record_o_auth_grant_type.RegistryRecordOAuthGrantType"
    ]
    """<p>The OAuth 2.0 grant type used to obtain access tokens. A GitHub skill source requires <code>AUTHORIZATION_CODE</code>. Other sources, such as MCP server and A2A agent card sources, use <code>CLIENT_CREDENTIALS</code>. A GitHub source takes exactly one OAuth credential provider, in the registry's Amazon Web Services account and Region. Only an IAM role or IAM user in the account that owns the registry can set, synchronize, or reauthorize it, and the caller needs <code>bedrock-agentcore:GetWorkloadAccessTokenForUserId</code> and <code>bedrock-agentcore:GetResourceOauth2Token</code> on the registry's workload identity, <code>registry-</code> followed by the registry ID.</p>"""
    scopes: NotRequired["capo_agent_registry_control.types.scope_list.ScopeList"]
    """<p>The OAuth 2.0 scopes to request when obtaining access tokens.</p>"""
    custom_parameters: NotRequired[
        "capo_agent_registry_control.types.custom_parameter_map.CustomParameterMap"
    ]
    """<p>Additional parameters to include in the OAuth 2.0 token request.</p>"""
    return_url: NotRequired[
        "capo_agent_registry_control.types.o_auth_return_url.OAuthReturnUrl"
    ]
    """<p>The URL that the user's browser returns to after the user approves access on GitHub, for the <code>AUTHORIZATION_CODE</code> grant. There, your application completes the authorization by calling the Amazon Bedrock AgentCore Identity <code>CompleteResourceTokenAuth</code> operation with the <code>userId</code> from <code>authorizationData</code>. If you omit it, the user returns to the Amazon Web Services Agent Registry console, which completes the authorization when the user is signed in as the IAM principal that made the request. A request that joins an authorization already in progress uses the return URL of the request that started it.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RegistryRecordOAuthCredentialProvider) -> dict:
    out: dict = {}
    out["providerArn"] = value["provider_arn"]
    if "grant_type" in value:
        import capo_agent_registry_control.types.registry_record_o_auth_grant_type

        out["grantType"] = (
            capo_agent_registry_control.types.registry_record_o_auth_grant_type._serialize_json(
                value["grant_type"]
            )
        )
    if "scopes" in value:
        import capo_agent_registry_control.types.scope_list

        out["scopes"] = capo_agent_registry_control.types.scope_list._serialize_json(
            value["scopes"]
        )
    if "custom_parameters" in value:
        import capo_agent_registry_control.types.custom_parameter_map

        out["customParameters"] = (
            capo_agent_registry_control.types.custom_parameter_map._serialize_json(
                value["custom_parameters"]
            )
        )
    if "return_url" in value:
        out["returnUrl"] = value["return_url"]
    return out


def _deserialize_json(data: dict) -> RegistryRecordOAuthCredentialProvider:
    out: RegistryRecordOAuthCredentialProvider = {}  # type: ignore[typeddict-item]
    if data.get("providerArn") is not None:
        out["provider_arn"] = data["providerArn"]
    else:
        out["provider_arn"] = ""
    if data.get("grantType") is not None:
        import capo_agent_registry_control.types.registry_record_o_auth_grant_type

        out["grant_type"] = (
            capo_agent_registry_control.types.registry_record_o_auth_grant_type._deserialize_json(
                data["grantType"]
            )
        )
    if data.get("scopes") is not None:
        import capo_agent_registry_control.types.scope_list

        out["scopes"] = capo_agent_registry_control.types.scope_list._deserialize_json(
            data["scopes"]
        )
    if data.get("customParameters") is not None:
        import capo_agent_registry_control.types.custom_parameter_map

        out["custom_parameters"] = (
            capo_agent_registry_control.types.custom_parameter_map._deserialize_json(
                data["customParameters"]
            )
        )
    if data.get("returnUrl") is not None:
        out["return_url"] = data["returnUrl"]
    return out


def _redact_sensitive(value: RegistryRecordOAuthCredentialProvider) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "custom_parameters" in value:
        out["custom_parameters"] = "*** Sensitive Data Redacted ***"
    return out
