"""Generated from Smithy shape ``com.amazonaws.artifact#QueryIdentifiersList``."""

from typing import TypeAlias

QueryIdentifiersList: TypeAlias = list["int"]


# --- restJson1 ser/de ---
def _serialize_json(value: QueryIdentifiersList) -> list:
    return list(value)
