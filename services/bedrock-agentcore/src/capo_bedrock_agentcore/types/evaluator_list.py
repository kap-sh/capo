"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#EvaluatorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.evaluator

EvaluatorList: TypeAlias = list["capo_bedrock_agentcore.types.evaluator.Evaluator"]


# --- restJson1 ser/de ---
def _serialize_json(value: EvaluatorList) -> list:
    import capo_bedrock_agentcore.types.evaluator

    out: list = []
    for item in value:
        out.append(capo_bedrock_agentcore.types.evaluator._serialize_json(item))
    return out


def _deserialize_json(data: list) -> EvaluatorList:
    import capo_bedrock_agentcore.types.evaluator

    out: EvaluatorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock_agentcore.types.evaluator._deserialize_json(item))
    return out
