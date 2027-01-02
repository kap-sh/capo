"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#UpdatedMcpServerAdditionalDataFields``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.updated_mcp_tools_descriptor


class UpdatedMcpServerAdditionalDataFields(TypedDict, closed=True):
    tools: NotRequired[
        "capo_agent_registry_control.types.updated_mcp_tools_descriptor.UpdatedMcpToolsDescriptor"
    ]
    """<p>The patch for the MCP tools descriptor field.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatedMcpServerAdditionalDataFields) -> dict:
    out: dict = {}
    if "tools" in value:
        import capo_agent_registry_control.types.updated_mcp_tools_descriptor

        out["tools"] = (
            capo_agent_registry_control.types.updated_mcp_tools_descriptor._serialize_json(
                value["tools"]
            )
        )
    return out


def _redact_sensitive(value: UpdatedMcpServerAdditionalDataFields) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tools" in value:
        import capo_agent_registry_control.types.updated_mcp_tools_descriptor

        out["tools"] = (
            capo_agent_registry_control.types.updated_mcp_tools_descriptor._redact_sensitive(
                value["tools"]
            )
        )
    return out
