"""Generated from Smithy shape ``com.amazonaws.qconnect#AIAgentVersionSummary``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.ai_agent_summary
    import capo_qconnect.types.version


class AIAgentVersionSummary(TypedDict, closed=True):
    ai_agent_summary: NotRequired["capo_qconnect.types.ai_agent_summary.AIAgentSummary"]
    """<p>The data for the summary of the AI Agent version.</p>"""
    version_number: NotRequired["capo_qconnect.types.version.Version"]
    """<p>The version number for this AI Agent version.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AIAgentVersionSummary:
    out: AIAgentVersionSummary = {}  # type: ignore[typeddict-item]
    if data.get("aiAgentSummary") is not None:
        import capo_qconnect.types.ai_agent_summary

        out["ai_agent_summary"] = (
            capo_qconnect.types.ai_agent_summary._deserialize_json(
                data["aiAgentSummary"]
            )
        )
    if data.get("versionNumber") is not None:
        out["version_number"] = data["versionNumber"]
    return out


def _redact_sensitive(value: AIAgentVersionSummary) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "ai_agent_summary" in value:
        import capo_qconnect.types.ai_agent_summary

        out["ai_agent_summary"] = (
            capo_qconnect.types.ai_agent_summary._redact_sensitive(
                value["ai_agent_summary"]
            )
        )
    return out
