"""Generated from Smithy shape ``com.amazonaws.connect#PromptSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.prompt_summary

PromptSummaryList: TypeAlias = list["capo_connect.types.prompt_summary.PromptSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PromptSummaryList:
    import capo_connect.types.prompt_summary

    out: PromptSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.prompt_summary._deserialize_json(item))
    return out
