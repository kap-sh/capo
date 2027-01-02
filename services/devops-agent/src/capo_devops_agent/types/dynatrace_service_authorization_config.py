"""Generated from Smithy shape ``com.amazonaws.devopsagent#DynatraceServiceAuthorizationConfig``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_devops_agent.errors import SerializationError
from capo_devops_agent.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_devops_agent.types.dynatrace_o_auth_client_credentials_config


class DynatraceServiceAuthorizationConfigOAuthClientCredentialsMember(
    TypedDict, closed=True
):
    oAuthClientCredentials: "capo_devops_agent.types.dynatrace_o_auth_client_credentials_config.DynatraceOAuthClientCredentialsConfig"


DynatraceServiceAuthorizationConfig: TypeAlias = (
    DynatraceServiceAuthorizationConfigOAuthClientCredentialsMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: DynatraceServiceAuthorizationConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"DynatraceServiceAuthorizationConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "oAuthClientCredentials" in value:
        import capo_devops_agent.types.dynatrace_o_auth_client_credentials_config

        return {
            "oAuthClientCredentials": capo_devops_agent.types.dynatrace_o_auth_client_credentials_config._serialize_json(
                value["oAuthClientCredentials"]
            )
        }
    else:
        raise SerializationError(
            "DynatraceServiceAuthorizationConfig: no variant present"
        )
