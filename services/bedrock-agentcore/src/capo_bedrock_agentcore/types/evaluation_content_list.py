"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#EvaluationContentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.evaluation_content

EvaluationContentList: TypeAlias = list[
    "capo_bedrock_agentcore.types.evaluation_content.EvaluationContent"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EvaluationContentList) -> list:
    import capo_bedrock_agentcore.types.evaluation_content

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_agentcore.types.evaluation_content._serialize_json(item)
        )
    return out
