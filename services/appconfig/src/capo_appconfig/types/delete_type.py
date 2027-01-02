"""Generated from Smithy shape ``com.amazonaws.appconfig#DeleteType``."""

from typing import Literal, TypeAlias

DeleteType: TypeAlias = Literal[
    "ARCHIVE",
    "DESTROY",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteType) -> str:
    return value
