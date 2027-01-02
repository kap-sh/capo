"""Generated from Smithy shape ``com.amazonaws.workdocs#SearchCollectionType``."""

from typing import Literal, TypeAlias

SearchCollectionType: TypeAlias = Literal[
    "OWNED",
    "SHARED_WITH_ME",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchCollectionType) -> str:
    return value
