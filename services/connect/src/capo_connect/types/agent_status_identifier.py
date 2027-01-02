"""Generated from Smithy shape ``com.amazonaws.connect#AgentStatusIdentifier``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.agent_status_id
    import capo_connect.types.arn


class AgentStatusIdentifier(TypedDict, closed=True):
    arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the agent status.</p>"""
    id: NotRequired["capo_connect.types.agent_status_id.AgentStatusId"]
    """<p>The identifier of the agent status.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AgentStatusIdentifier:
    out: AgentStatusIdentifier = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    return out
