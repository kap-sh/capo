"""Generated from Smithy shape ``com.amazonaws.quicksight#EmbeddingIdentityType``."""

from typing import Literal, TypeAlias

EmbeddingIdentityType: TypeAlias = Literal[
    "IAM",
    "QUICKSIGHT",
    "ANONYMOUS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: EmbeddingIdentityType) -> str:
    return value
