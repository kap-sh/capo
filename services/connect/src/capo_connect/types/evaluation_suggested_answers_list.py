"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationSuggestedAnswersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.evaluation_suggested_answer

EvaluationSuggestedAnswersList: TypeAlias = list[
    "capo_connect.types.evaluation_suggested_answer.EvaluationSuggestedAnswer"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EvaluationSuggestedAnswersList:
    import capo_connect.types.evaluation_suggested_answer

    out: EvaluationSuggestedAnswersList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.evaluation_suggested_answer._deserialize_json(item)
        )
    return out
