"""Generated from Smithy shape ``com.amazonaws.connect#DescribeAgentStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.agent_status


class DescribeAgentStatusResponse(TypedDict, closed=True):
    agent_status: NotRequired["capo_connect.types.agent_status.AgentStatus"]
    """<p>The agent status.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeAgentStatusResponse:
    out: DescribeAgentStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("AgentStatus") is not None:
        import capo_connect.types.agent_status

        out["agent_status"] = capo_connect.types.agent_status._deserialize_json(
            data["AgentStatus"]
        )
    return out
