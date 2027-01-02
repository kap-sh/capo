"""Generated from Smithy shape ``com.amazonaws.connect#AiAgentInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.ai_agent_version_id
    import capo_connect.types.ai_use_case
    import capo_connect.types.boolean


class AiAgentInfo(TypedDict, closed=True):
    ai_use_case: NotRequired["capo_connect.types.ai_use_case.AiUseCase"]
    """<p> The use case or scenario for which the AI agent is involved in the contact </p>"""
    ai_agent_version_id: NotRequired[
        "capo_connect.types.ai_agent_version_id.AiAgentVersionId"
    ]
    """<p> The unique identifier that specifies both the AI agent ID and its version number that was involved in the contact </p>"""
    ai_agent_escalated: "capo_connect.types.boolean.Boolean"
    """<p> A boolean flag indicating whether the contact initially handled by this AI agent was escalated to a human agent. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AiAgentInfo:
    out: AiAgentInfo = {}  # type: ignore[typeddict-item]
    if data.get("AiUseCase") is not None:
        import capo_connect.types.ai_use_case

        out["ai_use_case"] = capo_connect.types.ai_use_case._deserialize_json(
            data["AiUseCase"]
        )
    if data.get("AiAgentVersionId") is not None:
        out["ai_agent_version_id"] = data["AiAgentVersionId"]
    if data.get("AiAgentEscalated") is not None:
        out["ai_agent_escalated"] = data["AiAgentEscalated"]
    else:
        out["ai_agent_escalated"] = False
    return out
