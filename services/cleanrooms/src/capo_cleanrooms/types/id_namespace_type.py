"""Generated from Smithy shape ``com.amazonaws.cleanrooms#IdNamespaceType``."""

from typing import Literal, TypeAlias, cast

IdNamespaceType: TypeAlias = Literal[
    "SOURCE",
    "TARGET",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> IdNamespaceType:
    return cast(IdNamespaceType, data)
