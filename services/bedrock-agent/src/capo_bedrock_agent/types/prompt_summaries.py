"""Generated from Smithy shape ``com.amazonaws.bedrockagent#PromptSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent.types.prompt_summary

PromptSummaries: TypeAlias = list[
    "capo_bedrock_agent.types.prompt_summary.PromptSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PromptSummaries:
    import capo_bedrock_agent.types.prompt_summary

    out: PromptSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock_agent.types.prompt_summary._deserialize_json(item))
    return out
