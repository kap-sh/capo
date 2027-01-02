"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#BatchEvaluationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.batch_evaluation_summary

BatchEvaluationSummaryList: TypeAlias = list[
    "capo_bedrock_agentcore.types.batch_evaluation_summary.BatchEvaluationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchEvaluationSummaryList:
    import capo_bedrock_agentcore.types.batch_evaluation_summary

    out: BatchEvaluationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore.types.batch_evaluation_summary._deserialize_json(
                item
            )
        )
    return out
