"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationScoresMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.evaluation_score
    import capo_connect.types.resource_id

EvaluationScoresMap: TypeAlias = dict[
    "capo_connect.types.resource_id.ResourceId",
    "capo_connect.types.evaluation_score.EvaluationScore",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EvaluationScoresMap:
    out: EvaluationScoresMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_connect.types.evaluation_score

        out[key] = capo_connect.types.evaluation_score._deserialize_json(value)
    return out
