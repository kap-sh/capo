"""Generated from Smithy shape ``com.amazonaws.wellarchitected#QuestionPriority``."""

from typing import Literal, TypeAlias

QuestionPriority: TypeAlias = Literal[
    "PRIORITIZED",
    "NONE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: QuestionPriority) -> str:
    return value
