"""Generated from Smithy shape ``com.amazonaws.bedrockagent#KnowledgeBaseSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent.types.knowledge_base_summary

KnowledgeBaseSummaries: TypeAlias = list[
    "capo_bedrock_agent.types.knowledge_base_summary.KnowledgeBaseSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> KnowledgeBaseSummaries:
    import capo_bedrock_agent.types.knowledge_base_summary

    out: KnowledgeBaseSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agent.types.knowledge_base_summary._deserialize_json(item)
        )
    return out
