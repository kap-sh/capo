"""Generated from Smithy shape ``com.amazonaws.wellarchitected#LensStatusType``."""

from typing import Literal, TypeAlias

LensStatusType: TypeAlias = Literal[
    "ALL",
    "DRAFT",
    "PUBLISHED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: LensStatusType) -> str:
    return value
