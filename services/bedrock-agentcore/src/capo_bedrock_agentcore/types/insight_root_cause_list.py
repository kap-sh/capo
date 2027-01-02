"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#InsightRootCauseList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.insight_root_cause

InsightRootCauseList: TypeAlias = list[
    "capo_bedrock_agentcore.types.insight_root_cause.InsightRootCause"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InsightRootCauseList:
    import capo_bedrock_agentcore.types.insight_root_cause

    out: InsightRootCauseList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore.types.insight_root_cause._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: InsightRootCauseList) -> list[Any]:
    import capo_bedrock_agentcore.types.insight_root_cause

    return [
        capo_bedrock_agentcore.types.insight_root_cause._redact_sensitive(item)
        for item in value
    ]
