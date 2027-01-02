"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#AffectedSessionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.affected_session

AffectedSessionList: TypeAlias = list[
    "capo_bedrock_agentcore.types.affected_session.AffectedSession"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AffectedSessionList:
    import capo_bedrock_agentcore.types.affected_session

    out: AffectedSessionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore.types.affected_session._deserialize_json(item)
        )
    return out
