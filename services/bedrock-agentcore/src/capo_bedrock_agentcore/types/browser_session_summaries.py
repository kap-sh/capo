"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#BrowserSessionSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.browser_session_summary

BrowserSessionSummaries: TypeAlias = list[
    "capo_bedrock_agentcore.types.browser_session_summary.BrowserSessionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BrowserSessionSummaries:
    import capo_bedrock_agentcore.types.browser_session_summary

    out: BrowserSessionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore.types.browser_session_summary._deserialize_json(item)
        )
    return out
