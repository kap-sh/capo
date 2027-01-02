"""Generated from Smithy shape ``com.amazonaws.wellarchitected#AnswerSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.answer_summary

AnswerSummaries: TypeAlias = list[
    "capo_wellarchitected.types.answer_summary.AnswerSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnswerSummaries:
    import capo_wellarchitected.types.answer_summary

    out: AnswerSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wellarchitected.types.answer_summary._deserialize_json(item))
    return out
