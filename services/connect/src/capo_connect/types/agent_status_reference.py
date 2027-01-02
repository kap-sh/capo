"""Generated from Smithy shape ``com.amazonaws.connect#AgentStatusReference``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.agent_status_name
    import capo_connect.types.arn
    import capo_connect.types.timestamp


class AgentStatusReference(TypedDict, closed=True):
    status_start_timestamp: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The start timestamp of the agent's status.</p>"""
    status_arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the agent's status.</p>"""
    status_name: NotRequired["capo_connect.types.agent_status_name.AgentStatusName"]
    """<p>The name of the agent status.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AgentStatusReference:
    out: AgentStatusReference = {}  # type: ignore[typeddict-item]
    if data.get("StatusStartTimestamp") is not None:
        import capo_connect.types.timestamp

        out["status_start_timestamp"] = capo_connect.types.timestamp._deserialize_json(
            data["StatusStartTimestamp"]
        )
    if data.get("StatusArn") is not None:
        out["status_arn"] = data["StatusArn"]
    if data.get("StatusName") is not None:
        out["status_name"] = data["StatusName"]
    return out
