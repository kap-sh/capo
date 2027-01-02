"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#GetEventInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.actor_id
    import capo_bedrock_agentcore.types.event_id
    import capo_bedrock_agentcore.types.memory_id
    import capo_bedrock_agentcore.types.session_id


class GetEventInput(TypedDict, closed=True):
    memory_id: "capo_bedrock_agentcore.types.memory_id.MemoryId"
    """<p>The identifier of the AgentCore Memory resource containing the event.</p>"""
    session_id: "capo_bedrock_agentcore.types.session_id.SessionId"
    """<p>The identifier of the session containing the event.</p>"""
    actor_id: "capo_bedrock_agentcore.types.actor_id.ActorId"
    """<p>The identifier of the actor associated with the event.</p>"""
    event_id: "capo_bedrock_agentcore.types.event_id.EventId"
    """<p>The identifier of the event to retrieve.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetEventInput) -> dict:
    out: dict = {}
    return out
