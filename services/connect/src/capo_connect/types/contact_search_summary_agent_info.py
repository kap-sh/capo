"""Generated from Smithy shape ``com.amazonaws.connect#ContactSearchSummaryAgentInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.agent_resource_id
    import capo_connect.types.timestamp


class ContactSearchSummaryAgentInfo(TypedDict, closed=True):
    id: NotRequired["capo_connect.types.agent_resource_id.AgentResourceId"]
    """<p>The identifier of the agent who accepted the contact.</p>"""
    connected_to_agent_timestamp: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp when the contact was connected to the agent.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ContactSearchSummaryAgentInfo:
    out: ContactSearchSummaryAgentInfo = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("ConnectedToAgentTimestamp") is not None:
        import capo_connect.types.timestamp

        out["connected_to_agent_timestamp"] = (
            capo_connect.types.timestamp._deserialize_json(
                data["ConnectedToAgentTimestamp"]
            )
        )
    return out
