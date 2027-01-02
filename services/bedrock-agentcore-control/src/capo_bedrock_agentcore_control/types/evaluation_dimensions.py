"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#EvaluationDimensions``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.evaluation_dimension

EvaluationDimensions: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.evaluation_dimension.EvaluationDimension"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EvaluationDimensions) -> list:
    import capo_bedrock_agentcore_control.types.evaluation_dimension

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_agentcore_control.types.evaluation_dimension._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> EvaluationDimensions:
    import capo_bedrock_agentcore_control.types.evaluation_dimension

    out: EvaluationDimensions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore_control.types.evaluation_dimension._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: EvaluationDimensions) -> list[Any]:
    import capo_bedrock_agentcore_control.types.evaluation_dimension

    return [
        capo_bedrock_agentcore_control.types.evaluation_dimension._redact_sensitive(
            item
        )
        for item in value
    ]
