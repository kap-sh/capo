"""Generated from Smithy shape ``com.amazonaws.context#GetAgentContextRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.agent_context_identifier


class GetAgentContextRequest(TypedDict, closed=True):
    agent_context_id: (
        "capo_context.types.agent_context_identifier.AgentContextIdentifier"
    )
    """<p>The agent context to return, by its ID or ARN.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetAgentContextRequest) -> dict:
    out: dict = {}
    out["agentContextId"] = value["agent_context_id"]
    return out
