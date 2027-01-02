"""Generated from Smithy shape ``com.amazonaws.connect#ContactEvaluations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.contact_evaluation
    import capo_connect.types.evaluation_id

ContactEvaluations: TypeAlias = dict[
    "capo_connect.types.evaluation_id.EvaluationId",
    "capo_connect.types.contact_evaluation.ContactEvaluation",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ContactEvaluations:
    out: ContactEvaluations = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_connect.types.contact_evaluation

        out[key] = capo_connect.types.contact_evaluation._deserialize_json(value)
    return out
