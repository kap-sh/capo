"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationAnswersOutputMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.evaluation_answer_output
    import capo_connect.types.resource_id

EvaluationAnswersOutputMap: TypeAlias = dict[
    "capo_connect.types.resource_id.ResourceId",
    "capo_connect.types.evaluation_answer_output.EvaluationAnswerOutput",
]


# --- restJson1 ser/de ---
def deserialize_json(data: dict) -> EvaluationAnswersOutputMap:
    out: EvaluationAnswersOutputMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_connect.types.evaluation_answer_output

        out[key] = capo_connect.types.evaluation_answer_output.deserialize_json(value)
    return out
