"""Generated from Smithy shape ``com.amazonaws.connect#WisdomInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.ai_agents
    import capo_connect.types.arn


class WisdomInfo(TypedDict, closed=True):
    session_arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the Wisdom session.</p>"""
    ai_agents: NotRequired["capo_connect.types.ai_agents.AiAgents"]
    """<p>The array of AI agents involved in the contact.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WisdomInfo:
    out: WisdomInfo = {}  # type: ignore[typeddict-item]
    if data.get("SessionArn") is not None:
        out["session_arn"] = data["SessionArn"]
    if data.get("AiAgents") is not None:
        import capo_connect.types.ai_agents

        out["ai_agents"] = capo_connect.types.ai_agents._deserialize_json(
            data["AiAgents"]
        )
    return out
