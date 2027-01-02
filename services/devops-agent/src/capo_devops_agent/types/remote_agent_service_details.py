"""Generated from Smithy shape ``com.amazonaws.devopsagent#RemoteAgentServiceDetails``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.description
    import capo_devops_agent.types.remote_agent_authorization_config
    import capo_devops_agent.types.remote_agent_endpoint
    import capo_devops_agent.types.remote_agent_name


class RemoteAgentServiceDetails(TypedDict, closed=True):
    name: "capo_devops_agent.types.remote_agent_name.RemoteAgentName"
    endpoint: "capo_devops_agent.types.remote_agent_endpoint.RemoteAgentEndpoint"
    description: NotRequired["capo_devops_agent.types.description.Description"]
    authorization_config: "capo_devops_agent.types.remote_agent_authorization_config.RemoteAgentAuthorizationConfig"
    """<p>Remote agent authorization configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RemoteAgentServiceDetails) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    out["endpoint"] = value["endpoint"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_devops_agent.types.remote_agent_authorization_config

    out["authorizationConfig"] = (
        capo_devops_agent.types.remote_agent_authorization_config._serialize_json(
            value["authorization_config"]
        )
    )
    return out


def _redact_sensitive(value: RemoteAgentServiceDetails) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "authorization_config" in value:
        import capo_devops_agent.types.remote_agent_authorization_config

        out["authorization_config"] = (
            capo_devops_agent.types.remote_agent_authorization_config._redact_sensitive(
                value["authorization_config"]
            )
        )
    return out
