"""Generated from Smithy shape ``com.amazonaws.wellarchitected#QuestionDifferences``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.question_difference

QuestionDifferences: TypeAlias = list[
    "capo_wellarchitected.types.question_difference.QuestionDifference"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QuestionDifferences:
    import capo_wellarchitected.types.question_difference

    out: QuestionDifferences = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wellarchitected.types.question_difference._deserialize_json(item)
        )
    return out
