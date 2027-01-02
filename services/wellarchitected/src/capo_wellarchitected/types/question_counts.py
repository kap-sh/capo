"""Generated from Smithy shape ``com.amazonaws.wellarchitected#QuestionCounts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.count
    import capo_wellarchitected.types.question

QuestionCounts: TypeAlias = dict[
    "capo_wellarchitected.types.question.Question",
    "capo_wellarchitected.types.count.Count",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> QuestionCounts:
    out: QuestionCounts = {}
    for key, value in data.items():
        import capo_wellarchitected.types.question

        if value is None:
            continue
        out[capo_wellarchitected.types.question._deserialize_json(key)] = value
    return out
