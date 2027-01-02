"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#McpServerAdditionalData``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.mcp_tools_descriptor


class McpServerAdditionalData(TypedDict, closed=True):
    tools: NotRequired[
        "capo_agent_registry_control.types.mcp_tools_descriptor.McpToolsDescriptor"
    ]
    """<p>The MCP tools descriptor that defines the tools exposed by the MCP server.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: McpServerAdditionalData) -> dict:
    out: dict = {}
    if "tools" in value:
        import capo_agent_registry_control.types.mcp_tools_descriptor

        out["tools"] = (
            capo_agent_registry_control.types.mcp_tools_descriptor._serialize_json(
                value["tools"]
            )
        )
    return out


def _deserialize_json(data: dict) -> McpServerAdditionalData:
    out: McpServerAdditionalData = {}  # type: ignore[typeddict-item]
    if data.get("tools") is not None:
        import capo_agent_registry_control.types.mcp_tools_descriptor

        out["tools"] = (
            capo_agent_registry_control.types.mcp_tools_descriptor._deserialize_json(
                data["tools"]
            )
        )
    return out


def _redact_sensitive(value: McpServerAdditionalData) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tools" in value:
        import capo_agent_registry_control.types.mcp_tools_descriptor

        out["tools"] = (
            capo_agent_registry_control.types.mcp_tools_descriptor._redact_sensitive(
                value["tools"]
            )
        )
    return out
