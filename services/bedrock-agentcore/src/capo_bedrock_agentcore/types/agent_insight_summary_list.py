"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#AgentInsightSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.agent_insight_summary

AgentInsightSummaryList: TypeAlias = list[
    "capo_bedrock_agentcore.types.agent_insight_summary.AgentInsightSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AgentInsightSummaryList:
    import capo_bedrock_agentcore.types.agent_insight_summary

    out: AgentInsightSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore.types.agent_insight_summary._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: AgentInsightSummaryList) -> list[Any]:
    import capo_bedrock_agentcore.types.agent_insight_summary

    return [
        capo_bedrock_agentcore.types.agent_insight_summary._redact_sensitive(item)
        for item in value
    ]
