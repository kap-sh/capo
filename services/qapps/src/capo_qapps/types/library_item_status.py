"""Generated from Smithy shape ``com.amazonaws.qapps#LibraryItemStatus``."""

from typing import Literal, TypeAlias

LibraryItemStatus: TypeAlias = Literal[
    "PUBLISHED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: LibraryItemStatus) -> str:
    return value
