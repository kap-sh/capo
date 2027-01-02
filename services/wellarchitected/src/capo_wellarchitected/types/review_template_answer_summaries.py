"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ReviewTemplateAnswerSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.review_template_answer_summary

ReviewTemplateAnswerSummaries: TypeAlias = list[
    "capo_wellarchitected.types.review_template_answer_summary.ReviewTemplateAnswerSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ReviewTemplateAnswerSummaries:
    import capo_wellarchitected.types.review_template_answer_summary

    out: ReviewTemplateAnswerSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wellarchitected.types.review_template_answer_summary._deserialize_json(
                item
            )
        )
    return out
