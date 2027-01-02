"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#EvaluationResults``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.evaluation_result_content

EvaluationResults: TypeAlias = list[
    "capo_bedrock_agentcore.types.evaluation_result_content.EvaluationResultContent"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EvaluationResults:
    import capo_bedrock_agentcore.types.evaluation_result_content

    out: EvaluationResults = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore.types.evaluation_result_content._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: EvaluationResults) -> list[Any]:
    import capo_bedrock_agentcore.types.evaluation_result_content

    return [
        capo_bedrock_agentcore.types.evaluation_result_content._redact_sensitive(item)
        for item in value
    ]
