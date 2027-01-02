"""Generated from Smithy shape ``com.amazonaws.qconnect#AIPromptSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.ai_prompt_summary

AIPromptSummaryList: TypeAlias = list[
    "capo_qconnect.types.ai_prompt_summary.AIPromptSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AIPromptSummaryList:
    import capo_qconnect.types.ai_prompt_summary

    out: AIPromptSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qconnect.types.ai_prompt_summary._deserialize_json(item))
    return out
