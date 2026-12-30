"""Generated from Smithy shape ``com.amazonaws.wellarchitected#Question``."""

from typing import Literal, TypeAlias, cast

Question: TypeAlias = Literal[
    "UNANSWERED",
    "ANSWERED",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> Question:
    return cast(Question, data)
