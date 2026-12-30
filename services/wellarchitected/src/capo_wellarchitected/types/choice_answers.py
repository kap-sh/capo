"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ChoiceAnswers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.choice_answer

ChoiceAnswers: TypeAlias = list["capo_wellarchitected.types.choice_answer.ChoiceAnswer"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ChoiceAnswers:
    import capo_wellarchitected.types.choice_answer

    out: ChoiceAnswers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wellarchitected.types.choice_answer.deserialize_json(item))
    return out
