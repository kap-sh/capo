"""Generated from Smithy shape ``com.amazonaws.elementalinference#QuestionSetSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elementalinference.types.question_set_summary

QuestionSetSummaryList: TypeAlias = list[
    "capo_elementalinference.types.question_set_summary.QuestionSetSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QuestionSetSummaryList:
    import capo_elementalinference.types.question_set_summary

    out: QuestionSetSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_elementalinference.types.question_set_summary._deserialize_json(item)
        )
    return out
