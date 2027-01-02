"""Generated from Smithy shape ``com.amazonaws.devopsagent#ServiceNowServiceAuthorizationConfig``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_devops_agent.errors import SerializationError
from capo_devops_agent.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_devops_agent.types.service_now_o_auth_client_credentials_config


class ServiceNowServiceAuthorizationConfigOAuthClientCredentialsMember(
    TypedDict, closed=True
):
    oAuthClientCredentials: "capo_devops_agent.types.service_now_o_auth_client_credentials_config.ServiceNowOAuthClientCredentialsConfig"


ServiceNowServiceAuthorizationConfig: TypeAlias = (
    ServiceNowServiceAuthorizationConfigOAuthClientCredentialsMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ServiceNowServiceAuthorizationConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ServiceNowServiceAuthorizationConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "oAuthClientCredentials" in value:
        import capo_devops_agent.types.service_now_o_auth_client_credentials_config

        return {
            "oAuthClientCredentials": capo_devops_agent.types.service_now_o_auth_client_credentials_config._serialize_json(
                value["oAuthClientCredentials"]
            )
        }
    else:
        raise SerializationError(
            "ServiceNowServiceAuthorizationConfig: no variant present"
        )


def _redact_sensitive(value: ServiceNowServiceAuthorizationConfig) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "oAuthClientCredentials" in value:
        import capo_devops_agent.types.service_now_o_auth_client_credentials_config

        out["oAuthClientCredentials"] = (
            capo_devops_agent.types.service_now_o_auth_client_credentials_config._redact_sensitive(
                value["oAuthClientCredentials"]
            )
        )
    return out
