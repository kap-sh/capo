"""Generated from Smithy shape ``com.amazonaws.workdocs#SearchQueryScopeType``."""

from typing import Literal, TypeAlias

SearchQueryScopeType: TypeAlias = Literal[
    "NAME",
    "CONTENT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchQueryScopeType) -> str:
    return value
