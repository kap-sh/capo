"""Generated from Smithy shape ``com.amazonaws.qconnect#UpdateAIAgentResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.ai_agent_data


class UpdateAIAgentResponse(TypedDict, closed=True):
    ai_agent: NotRequired["capo_qconnect.types.ai_agent_data.AIAgentData"]
    """<p>The data of the updated Amazon Q in Connect AI Agent.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateAIAgentResponse:
    out: UpdateAIAgentResponse = {}  # type: ignore[typeddict-item]
    if data.get("aiAgent") is not None:
        import capo_qconnect.types.ai_agent_data

        out["ai_agent"] = capo_qconnect.types.ai_agent_data._deserialize_json(
            data["aiAgent"]
        )
    return out


def _redact_sensitive(value: UpdateAIAgentResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "ai_agent" in value:
        import capo_qconnect.types.ai_agent_data

        out["ai_agent"] = capo_qconnect.types.ai_agent_data._redact_sensitive(
            value["ai_agent"]
        )
    return out
