"""Generated from Smithy shape ``com.amazonaws.devopsagent#MCPServerDetails``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.description
    import capo_devops_agent.types.mcp_server_authorization_config
    import capo_devops_agent.types.mcp_server_endpoint
    import capo_devops_agent.types.mcp_server_name


class MCPServerDetails(TypedDict, closed=True):
    name: "capo_devops_agent.types.mcp_server_name.MCPServerName"
    """<p>MCP server name.</p>"""
    endpoint: "capo_devops_agent.types.mcp_server_endpoint.MCPServerEndpoint"
    """<p>MCP server endpoint URL.</p>"""
    description: NotRequired["capo_devops_agent.types.description.Description"]
    """<p>Optional description for the MCP server.</p>"""
    authorization_config: "capo_devops_agent.types.mcp_server_authorization_config.MCPServerAuthorizationConfig"
    """<p>MCP server authorization configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MCPServerDetails) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    out["endpoint"] = value["endpoint"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_devops_agent.types.mcp_server_authorization_config

    out["authorizationConfig"] = (
        capo_devops_agent.types.mcp_server_authorization_config._serialize_json(
            value["authorization_config"]
        )
    )
    return out


def _redact_sensitive(value: MCPServerDetails) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "authorization_config" in value:
        import capo_devops_agent.types.mcp_server_authorization_config

        out["authorization_config"] = (
            capo_devops_agent.types.mcp_server_authorization_config._redact_sensitive(
                value["authorization_config"]
            )
        )
    return out
