"""Generated from Smithy shape ``com.amazonaws.qconnect#AIPromptVersionSummariesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.ai_prompt_version_summary

AIPromptVersionSummariesList: TypeAlias = list[
    "capo_qconnect.types.ai_prompt_version_summary.AIPromptVersionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AIPromptVersionSummariesList:
    import capo_qconnect.types.ai_prompt_version_summary

    out: AIPromptVersionSummariesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_qconnect.types.ai_prompt_version_summary._deserialize_json(item)
        )
    return out
