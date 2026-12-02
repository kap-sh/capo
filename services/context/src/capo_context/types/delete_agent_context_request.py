"""Generated from Smithy shape ``com.amazonaws.context#DeleteAgentContextRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.agent_context_identifier


class DeleteAgentContextRequest(TypedDict, closed=True):
    agent_context_id: (
        "capo_context.types.agent_context_identifier.AgentContextIdentifier"
    )
    """<p>The agent context to delete, by its ID or ARN.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteAgentContextRequest) -> dict:
    out: dict = {}
    out["agentContextId"] = value["agent_context_id"]
    return out


def deserialize_cbor(data: dict) -> DeleteAgentContextRequest:
    out: DeleteAgentContextRequest = {}  # type: ignore[typeddict-item]
    if data.get("agentContextId") is not None:
        out["agent_context_id"] = data["agentContextId"]
    else:
        out["agent_context_id"] = ""
    return out
