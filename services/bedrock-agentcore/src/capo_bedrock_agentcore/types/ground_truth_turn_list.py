"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#GroundTruthTurnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.ground_truth_turn

GroundTruthTurnList: TypeAlias = list[
    "capo_bedrock_agentcore.types.ground_truth_turn.GroundTruthTurn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: GroundTruthTurnList) -> list:
    import capo_bedrock_agentcore.types.ground_truth_turn

    out: list = []
    for item in value:
        out.append(capo_bedrock_agentcore.types.ground_truth_turn._serialize_json(item))
    return out
