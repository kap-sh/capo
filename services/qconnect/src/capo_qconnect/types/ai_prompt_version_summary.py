"""Generated from Smithy shape ``com.amazonaws.qconnect#AIPromptVersionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.ai_prompt_summary
    import capo_qconnect.types.version


class AIPromptVersionSummary(TypedDict, closed=True):
    ai_prompt_summary: NotRequired[
        "capo_qconnect.types.ai_prompt_summary.AIPromptSummary"
    ]
    """<p>The date for the summary of the AI Prompt version.</p>"""
    version_number: NotRequired["capo_qconnect.types.version.Version"]
    """<p>The version number for this AI Prompt version.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AIPromptVersionSummary:
    out: AIPromptVersionSummary = {}  # type: ignore[typeddict-item]
    if data.get("aiPromptSummary") is not None:
        import capo_qconnect.types.ai_prompt_summary

        out["ai_prompt_summary"] = (
            capo_qconnect.types.ai_prompt_summary._deserialize_json(
                data["aiPromptSummary"]
            )
        )
    if data.get("versionNumber") is not None:
        out["version_number"] = data["versionNumber"]
    return out
