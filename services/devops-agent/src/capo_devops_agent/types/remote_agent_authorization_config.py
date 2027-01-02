"""Generated from Smithy shape ``com.amazonaws.devopsagent#RemoteAgentAuthorizationConfig``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_devops_agent.errors import SerializationError
from capo_devops_agent.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_devops_agent.types.remote_agent_api_key_config
    import capo_devops_agent.types.remote_agent_bearer_token_config
    import capo_devops_agent.types.remote_agent_o_auth_client_credentials_config


class RemoteAgentAuthorizationConfigApiKeyMember(TypedDict, closed=True):
    apiKey: (
        "capo_devops_agent.types.remote_agent_api_key_config.RemoteAgentAPIKeyConfig"
    )


class RemoteAgentAuthorizationConfigOAuthClientCredentialsMember(
    TypedDict, closed=True
):
    oAuthClientCredentials: "capo_devops_agent.types.remote_agent_o_auth_client_credentials_config.RemoteAgentOAuthClientCredentialsConfig"


class RemoteAgentAuthorizationConfigBearerTokenMember(TypedDict, closed=True):
    bearerToken: "capo_devops_agent.types.remote_agent_bearer_token_config.RemoteAgentBearerTokenConfig"


RemoteAgentAuthorizationConfig: TypeAlias = (
    RemoteAgentAuthorizationConfigApiKeyMember
    | RemoteAgentAuthorizationConfigOAuthClientCredentialsMember
    | RemoteAgentAuthorizationConfigBearerTokenMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: RemoteAgentAuthorizationConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RemoteAgentAuthorizationConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "apiKey" in value:
        import capo_devops_agent.types.remote_agent_api_key_config

        return {
            "apiKey": capo_devops_agent.types.remote_agent_api_key_config._serialize_json(
                value["apiKey"]
            )
        }
    elif "oAuthClientCredentials" in value:
        import capo_devops_agent.types.remote_agent_o_auth_client_credentials_config

        return {
            "oAuthClientCredentials": capo_devops_agent.types.remote_agent_o_auth_client_credentials_config._serialize_json(
                value["oAuthClientCredentials"]
            )
        }
    elif "bearerToken" in value:
        import capo_devops_agent.types.remote_agent_bearer_token_config

        return {
            "bearerToken": capo_devops_agent.types.remote_agent_bearer_token_config._serialize_json(
                value["bearerToken"]
            )
        }
    else:
        raise SerializationError("RemoteAgentAuthorizationConfig: no variant present")


def _redact_sensitive(value: RemoteAgentAuthorizationConfig) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "apiKey" in value:
        import capo_devops_agent.types.remote_agent_api_key_config

        out["apiKey"] = (
            capo_devops_agent.types.remote_agent_api_key_config._redact_sensitive(
                value["apiKey"]
            )
        )
    if "oAuthClientCredentials" in value:
        import capo_devops_agent.types.remote_agent_o_auth_client_credentials_config

        out["oAuthClientCredentials"] = (
            capo_devops_agent.types.remote_agent_o_auth_client_credentials_config._redact_sensitive(
                value["oAuthClientCredentials"]
            )
        )
    if "bearerToken" in value:
        import capo_devops_agent.types.remote_agent_bearer_token_config

        out["bearerToken"] = (
            capo_devops_agent.types.remote_agent_bearer_token_config._redact_sensitive(
                value["bearerToken"]
            )
        )
    return out
