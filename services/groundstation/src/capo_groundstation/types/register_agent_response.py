"""Generated from Smithy shape ``com.amazonaws.groundstation#RegisterAgentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.uuid


class RegisterAgentResponse(TypedDict, closed=True):
    agent_id: NotRequired["capo_groundstation.types.uuid.Uuid"]
    """<p>UUID of registered agent.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RegisterAgentResponse:
    out: RegisterAgentResponse = {}  # type: ignore[typeddict-item]
    if data.get("agentId") is not None:
        out["agent_id"] = data["agentId"]
    return out
