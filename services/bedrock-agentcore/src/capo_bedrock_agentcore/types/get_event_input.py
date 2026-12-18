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
def serialize_json(value: GetEventInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetEventInput:
    out: GetEventInput = {}  # type: ignore[typeddict-item]
    if data.get("memoryId") is not None:
        out["memory_id"] = data["memoryId"]
    else:
        out["memory_id"] = ""
    if data.get("sessionId") is not None:
        out["session_id"] = data["sessionId"]
    else:
        out["session_id"] = ""
    if data.get("actorId") is not None:
        out["actor_id"] = data["actorId"]
    else:
        out["actor_id"] = ""
    if data.get("eventId") is not None:
        out["event_id"] = data["eventId"]
    else:
        out["event_id"] = ""
    return out
