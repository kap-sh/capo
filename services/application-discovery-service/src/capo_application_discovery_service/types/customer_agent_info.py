"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#CustomerAgentInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_application_discovery_service.types.integer


class CustomerAgentInfo(TypedDict, closed=True):
    active_agents: "capo_application_discovery_service.types.integer.Integer"
    """<p>Number of active discovery agents.</p>"""
    healthy_agents: "capo_application_discovery_service.types.integer.Integer"
    """<p>Number of healthy discovery agents</p>"""
    black_listed_agents: "capo_application_discovery_service.types.integer.Integer"
    """<p>Number of blacklisted discovery agents.</p>"""
    shutdown_agents: "capo_application_discovery_service.types.integer.Integer"
    """<p>Number of discovery agents with status SHUTDOWN.</p>"""
    unhealthy_agents: "capo_application_discovery_service.types.integer.Integer"
    """<p>Number of unhealthy discovery agents.</p>"""
    total_agents: "capo_application_discovery_service.types.integer.Integer"
    """<p>Total number of discovery agents.</p>"""
    unknown_agents: "capo_application_discovery_service.types.integer.Integer"
    """<p>Number of unknown discovery agents.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CustomerAgentInfo:
    out: CustomerAgentInfo = {}  # type: ignore[typeddict-item]
    if data.get("activeAgents") is not None:
        out["active_agents"] = data["activeAgents"]
    else:
        out["active_agents"] = 0
    if data.get("healthyAgents") is not None:
        out["healthy_agents"] = data["healthyAgents"]
    else:
        out["healthy_agents"] = 0
    if data.get("blackListedAgents") is not None:
        out["black_listed_agents"] = data["blackListedAgents"]
    else:
        out["black_listed_agents"] = 0
    if data.get("shutdownAgents") is not None:
        out["shutdown_agents"] = data["shutdownAgents"]
    else:
        out["shutdown_agents"] = 0
    if data.get("unhealthyAgents") is not None:
        out["unhealthy_agents"] = data["unhealthyAgents"]
    else:
        out["unhealthy_agents"] = 0
    if data.get("totalAgents") is not None:
        out["total_agents"] = data["totalAgents"]
    else:
        out["total_agents"] = 0
    if data.get("unknownAgents") is not None:
        out["unknown_agents"] = data["unknownAgents"]
    else:
        out["unknown_agents"] = 0
    return out
