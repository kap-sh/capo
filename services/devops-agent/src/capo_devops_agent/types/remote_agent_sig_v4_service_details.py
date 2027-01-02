"""Generated from Smithy shape ``com.amazonaws.devopsagent#RemoteAgentSigV4ServiceDetails``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.description
    import capo_devops_agent.types.remote_agent_endpoint
    import capo_devops_agent.types.remote_agent_name
    import capo_devops_agent.types.remote_agent_sig_v4_authorization_config


class RemoteAgentSigV4ServiceDetails(TypedDict, closed=True):
    name: "capo_devops_agent.types.remote_agent_name.RemoteAgentName"
    endpoint: "capo_devops_agent.types.remote_agent_endpoint.RemoteAgentEndpoint"
    description: NotRequired["capo_devops_agent.types.description.Description"]
    authorization_config: "capo_devops_agent.types.remote_agent_sig_v4_authorization_config.RemoteAgentSigV4AuthorizationConfig"
    """<p>Remote agent SigV4 authorization configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RemoteAgentSigV4ServiceDetails) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    out["endpoint"] = value["endpoint"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_devops_agent.types.remote_agent_sig_v4_authorization_config

    out["authorizationConfig"] = (
        capo_devops_agent.types.remote_agent_sig_v4_authorization_config._serialize_json(
            value["authorization_config"]
        )
    )
    return out


def _redact_sensitive(value: RemoteAgentSigV4ServiceDetails) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    return out
