"""Generated from Smithy shape ``com.amazonaws.wellarchitected#QuestionMetric``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.best_practices
    import capo_wellarchitected.types.question_id
    import capo_wellarchitected.types.risk


class QuestionMetric(TypedDict, closed=True):
    question_id: NotRequired["capo_wellarchitected.types.question_id.QuestionId"]
    risk: NotRequired["capo_wellarchitected.types.risk.Risk"]
    best_practices: NotRequired[
        "capo_wellarchitected.types.best_practices.BestPractices"
    ]
    """<p>The best practices, or choices, that have been identified as contributing to risk in a question.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> QuestionMetric:
    out: QuestionMetric = {}  # type: ignore[typeddict-item]
    if data.get("QuestionId") is not None:
        out["question_id"] = data["QuestionId"]
    if data.get("Risk") is not None:
        import capo_wellarchitected.types.risk

        out["risk"] = capo_wellarchitected.types.risk._deserialize_json(data["Risk"])
    if data.get("BestPractices") is not None:
        import capo_wellarchitected.types.best_practices

        out["best_practices"] = (
            capo_wellarchitected.types.best_practices._deserialize_json(
                data["BestPractices"]
            )
        )
    return out
