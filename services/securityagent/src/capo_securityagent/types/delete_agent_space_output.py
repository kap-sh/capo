"""Generated from Smithy shape ``com.amazonaws.securityagent#DeleteAgentSpaceOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.agent_space_id


class DeleteAgentSpaceOutput(TypedDict, closed=True):
    agent_space_id: NotRequired["capo_securityagent.types.agent_space_id.AgentSpaceId"]
    """<p>The unique identifier of the deleted agent space.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteAgentSpaceOutput:
    out: DeleteAgentSpaceOutput = {}  # type: ignore[typeddict-item]
    if data.get("agentSpaceId") is not None:
        out["agent_space_id"] = data["agentSpaceId"]
    return out
