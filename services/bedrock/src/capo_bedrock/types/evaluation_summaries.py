"""Generated from Smithy shape ``com.amazonaws.bedrock#EvaluationSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.evaluation_summary

EvaluationSummaries: TypeAlias = list[
    "capo_bedrock.types.evaluation_summary.EvaluationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EvaluationSummaries:
    import capo_bedrock.types.evaluation_summary

    out: EvaluationSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock.types.evaluation_summary._deserialize_json(item))
    return out
