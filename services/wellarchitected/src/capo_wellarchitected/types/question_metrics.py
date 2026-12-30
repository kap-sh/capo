"""Generated from Smithy shape ``com.amazonaws.wellarchitected#QuestionMetrics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.question_metric

QuestionMetrics: TypeAlias = list[
    "capo_wellarchitected.types.question_metric.QuestionMetric"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> QuestionMetrics:
    import capo_wellarchitected.types.question_metric

    out: QuestionMetrics = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wellarchitected.types.question_metric.deserialize_json(item))
    return out
