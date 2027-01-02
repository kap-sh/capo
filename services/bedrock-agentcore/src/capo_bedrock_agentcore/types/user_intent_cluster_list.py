"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#UserIntentClusterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.user_intent_cluster

UserIntentClusterList: TypeAlias = list[
    "capo_bedrock_agentcore.types.user_intent_cluster.UserIntentCluster"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UserIntentClusterList:
    import capo_bedrock_agentcore.types.user_intent_cluster

    out: UserIntentClusterList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore.types.user_intent_cluster._deserialize_json(item)
        )
    return out
