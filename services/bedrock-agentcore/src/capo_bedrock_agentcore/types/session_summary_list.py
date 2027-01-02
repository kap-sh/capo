"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#SessionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.session_summary

SessionSummaryList: TypeAlias = list[
    "capo_bedrock_agentcore.types.session_summary.SessionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SessionSummaryList:
    import capo_bedrock_agentcore.types.session_summary

    out: SessionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock_agentcore.types.session_summary._deserialize_json(item))
    return out
