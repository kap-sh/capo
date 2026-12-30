"""Generated from Smithy shape ``com.amazonaws.elementalinference#FilterName``."""

from typing import Literal, TypeAlias

FilterName: TypeAlias = Literal["COMPETITOR",]


# --- restJson1 ser/de ---
def serialize_json(value: FilterName) -> str:
    return value
