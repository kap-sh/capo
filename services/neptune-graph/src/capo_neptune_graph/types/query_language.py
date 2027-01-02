"""Generated from Smithy shape ``com.amazonaws.neptunegraph#QueryLanguage``."""

from typing import Literal, TypeAlias

QueryLanguage: TypeAlias = Literal["OPEN_CYPHER",]


# --- restJson1 ser/de ---
def _serialize_json(value: QueryLanguage) -> str:
    return value
