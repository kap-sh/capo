"""Generated from Smithy shape ``com.amazonaws.geoplaces#SuggestResultItemType``."""

from typing import Literal, TypeAlias, cast

SuggestResultItemType: TypeAlias = Literal[
    "Place",
    "Query",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> SuggestResultItemType:
    return cast(SuggestResultItemType, data)
