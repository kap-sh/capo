"""Generated from Smithy shape ``com.amazonaws.devopsagent#NewRelicServiceAuthorizationConfig``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_devops_agent.errors import SerializationError
from capo_devops_agent.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_devops_agent.types.new_relic_api_key_config


class NewRelicServiceAuthorizationConfigApiKeyMember(TypedDict, closed=True):
    apiKey: "capo_devops_agent.types.new_relic_api_key_config.NewRelicApiKeyConfig"


NewRelicServiceAuthorizationConfig: TypeAlias = (
    NewRelicServiceAuthorizationConfigApiKeyMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: NewRelicServiceAuthorizationConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"NewRelicServiceAuthorizationConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "apiKey" in value:
        import capo_devops_agent.types.new_relic_api_key_config

        return {
            "apiKey": capo_devops_agent.types.new_relic_api_key_config._serialize_json(
                value["apiKey"]
            )
        }
    else:
        raise SerializationError(
            "NewRelicServiceAuthorizationConfig: no variant present"
        )


def _redact_sensitive(value: NewRelicServiceAuthorizationConfig) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "apiKey" in value:
        import capo_devops_agent.types.new_relic_api_key_config

        out["apiKey"] = (
            capo_devops_agent.types.new_relic_api_key_config._redact_sensitive(
                value["apiKey"]
            )
        )
    return out
