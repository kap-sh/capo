"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ChoiceAnswerSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.choice_answer_summary

ChoiceAnswerSummaries: TypeAlias = list[
    "capo_wellarchitected.types.choice_answer_summary.ChoiceAnswerSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ChoiceAnswerSummaries:
    import capo_wellarchitected.types.choice_answer_summary

    out: ChoiceAnswerSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wellarchitected.types.choice_answer_summary._deserialize_json(item)
        )
    return out
