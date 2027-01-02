"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#InsightList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.insight

InsightList: TypeAlias = list["capo_bedrock_agentcore.types.insight.Insight"]


# --- restJson1 ser/de ---
def _serialize_json(value: InsightList) -> list:
    import capo_bedrock_agentcore.types.insight

    out: list = []
    for item in value:
        out.append(capo_bedrock_agentcore.types.insight._serialize_json(item))
    return out


def _deserialize_json(data: list) -> InsightList:
    import capo_bedrock_agentcore.types.insight

    out: InsightList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock_agentcore.types.insight._deserialize_json(item))
    return out
