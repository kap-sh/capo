"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#AgentCoreRuntimeProtocolConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.agent_core_runtime_server_protocol


class AgentCoreRuntimeProtocolConfiguration(TypedDict, closed=True):
    server_protocol: NotRequired[
        "capo_agent_registry_control.types.agent_core_runtime_server_protocol.AgentCoreRuntimeServerProtocol"
    ]
    """<p>The server protocol used by the AgentCore Runtime, such as <code>MCP</code>, <code>HTTP</code>, <code>A2A</code>, or <code>AGUI</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AgentCoreRuntimeProtocolConfiguration) -> dict:
    out: dict = {}
    if "server_protocol" in value:
        import capo_agent_registry_control.types.agent_core_runtime_server_protocol

        out["serverProtocol"] = (
            capo_agent_registry_control.types.agent_core_runtime_server_protocol._serialize_json(
                value["server_protocol"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AgentCoreRuntimeProtocolConfiguration:
    out: AgentCoreRuntimeProtocolConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("serverProtocol") is not None:
        import capo_agent_registry_control.types.agent_core_runtime_server_protocol

        out["server_protocol"] = (
            capo_agent_registry_control.types.agent_core_runtime_server_protocol._deserialize_json(
                data["serverProtocol"]
            )
        )
    return out
