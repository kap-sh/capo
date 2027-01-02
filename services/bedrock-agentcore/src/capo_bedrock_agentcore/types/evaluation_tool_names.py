"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#EvaluationToolNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.evaluation_tool_name

EvaluationToolNames: TypeAlias = list[
    "capo_bedrock_agentcore.types.evaluation_tool_name.EvaluationToolName"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EvaluationToolNames) -> list:
    return list(value)
