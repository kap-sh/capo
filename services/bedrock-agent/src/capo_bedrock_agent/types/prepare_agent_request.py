"""Generated from Smithy shape ``com.amazonaws.bedrockagent#PrepareAgentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent.types.id


class PrepareAgentRequest(TypedDict, closed=True):
    agent_id: "capo_bedrock_agent.types.id.Id"
    """<p>The unique identifier of the agent for which to create a <code>DRAFT</code> version.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PrepareAgentRequest) -> dict:
    out: dict = {}
    return out
