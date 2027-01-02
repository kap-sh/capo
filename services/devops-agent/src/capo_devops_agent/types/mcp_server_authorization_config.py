"""Generated from Smithy shape ``com.amazonaws.devopsagent#MCPServerAuthorizationConfig``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_devops_agent.errors import SerializationError
from capo_devops_agent.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_devops_agent.types.mcp_server_api_key_config
    import capo_devops_agent.types.mcp_server_authorization_discovery_config
    import capo_devops_agent.types.mcp_server_bearer_token_config
    import capo_devops_agent.types.mcp_server_custom_headers_config
    import capo_devops_agent.types.mcp_server_o_auth3_lo_config
    import capo_devops_agent.types.mcp_server_o_auth_client_credentials_config


class MCPServerAuthorizationConfigOAuthClientCredentialsMember(TypedDict, closed=True):
    oAuthClientCredentials: "capo_devops_agent.types.mcp_server_o_auth_client_credentials_config.MCPServerOAuthClientCredentialsConfig"


class MCPServerAuthorizationConfigOAuth3LOMember(TypedDict, closed=True):
    oAuth3LO: (
        "capo_devops_agent.types.mcp_server_o_auth3_lo_config.MCPServerOAuth3LOConfig"
    )


class MCPServerAuthorizationConfigApiKeyMember(TypedDict, closed=True):
    apiKey: "capo_devops_agent.types.mcp_server_api_key_config.MCPServerAPIKeyConfig"


class MCPServerAuthorizationConfigBearerTokenMember(TypedDict, closed=True):
    bearerToken: "capo_devops_agent.types.mcp_server_bearer_token_config.MCPServerBearerTokenConfig"


class MCPServerAuthorizationConfigCustomHeadersMember(TypedDict, closed=True):
    customHeaders: "capo_devops_agent.types.mcp_server_custom_headers_config.MCPServerCustomHeadersConfig"


class MCPServerAuthorizationConfigAuthorizationDiscoveryMember(TypedDict, closed=True):
    authorizationDiscovery: "capo_devops_agent.types.mcp_server_authorization_discovery_config.MCPServerAuthorizationDiscoveryConfig"


MCPServerAuthorizationConfig: TypeAlias = (
    MCPServerAuthorizationConfigOAuthClientCredentialsMember
    | MCPServerAuthorizationConfigOAuth3LOMember
    | MCPServerAuthorizationConfigApiKeyMember
    | MCPServerAuthorizationConfigBearerTokenMember
    | MCPServerAuthorizationConfigCustomHeadersMember
    | MCPServerAuthorizationConfigAuthorizationDiscoveryMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: MCPServerAuthorizationConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"MCPServerAuthorizationConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "oAuthClientCredentials" in value:
        import capo_devops_agent.types.mcp_server_o_auth_client_credentials_config

        return {
            "oAuthClientCredentials": capo_devops_agent.types.mcp_server_o_auth_client_credentials_config._serialize_json(
                value["oAuthClientCredentials"]
            )
        }
    elif "oAuth3LO" in value:
        import capo_devops_agent.types.mcp_server_o_auth3_lo_config

        return {
            "oAuth3LO": capo_devops_agent.types.mcp_server_o_auth3_lo_config._serialize_json(
                value["oAuth3LO"]
            )
        }
    elif "apiKey" in value:
        import capo_devops_agent.types.mcp_server_api_key_config

        return {
            "apiKey": capo_devops_agent.types.mcp_server_api_key_config._serialize_json(
                value["apiKey"]
            )
        }
    elif "bearerToken" in value:
        import capo_devops_agent.types.mcp_server_bearer_token_config

        return {
            "bearerToken": capo_devops_agent.types.mcp_server_bearer_token_config._serialize_json(
                value["bearerToken"]
            )
        }
    elif "customHeaders" in value:
        import capo_devops_agent.types.mcp_server_custom_headers_config

        return {
            "customHeaders": capo_devops_agent.types.mcp_server_custom_headers_config._serialize_json(
                value["customHeaders"]
            )
        }
    elif "authorizationDiscovery" in value:
        import capo_devops_agent.types.mcp_server_authorization_discovery_config

        return {
            "authorizationDiscovery": capo_devops_agent.types.mcp_server_authorization_discovery_config._serialize_json(
                value["authorizationDiscovery"]
            )
        }
    else:
        raise SerializationError("MCPServerAuthorizationConfig: no variant present")


def _redact_sensitive(value: MCPServerAuthorizationConfig) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "oAuthClientCredentials" in value:
        import capo_devops_agent.types.mcp_server_o_auth_client_credentials_config

        out["oAuthClientCredentials"] = (
            capo_devops_agent.types.mcp_server_o_auth_client_credentials_config._redact_sensitive(
                value["oAuthClientCredentials"]
            )
        )
    if "oAuth3LO" in value:
        import capo_devops_agent.types.mcp_server_o_auth3_lo_config

        out["oAuth3LO"] = (
            capo_devops_agent.types.mcp_server_o_auth3_lo_config._redact_sensitive(
                value["oAuth3LO"]
            )
        )
    if "apiKey" in value:
        import capo_devops_agent.types.mcp_server_api_key_config

        out["apiKey"] = (
            capo_devops_agent.types.mcp_server_api_key_config._redact_sensitive(
                value["apiKey"]
            )
        )
    if "bearerToken" in value:
        import capo_devops_agent.types.mcp_server_bearer_token_config

        out["bearerToken"] = (
            capo_devops_agent.types.mcp_server_bearer_token_config._redact_sensitive(
                value["bearerToken"]
            )
        )
    if "customHeaders" in value:
        import capo_devops_agent.types.mcp_server_custom_headers_config

        out["customHeaders"] = (
            capo_devops_agent.types.mcp_server_custom_headers_config._redact_sensitive(
                value["customHeaders"]
            )
        )
    return out
