"""Generated from Smithy shape ``com.amazonaws.cloudsearchdomain#ContentType``."""

from typing import Literal, TypeAlias

ContentType: TypeAlias = Literal[
    "application/json",
    "application/xml",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ContentType) -> str:
    return value
