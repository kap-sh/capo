"""Generated from Smithy shape ``com.amazonaws.workdocs#ContentCategoryType``."""

from typing import Literal, TypeAlias

ContentCategoryType: TypeAlias = Literal[
    "IMAGE",
    "DOCUMENT",
    "PDF",
    "SPREADSHEET",
    "PRESENTATION",
    "AUDIO",
    "VIDEO",
    "SOURCE_CODE",
    "OTHER",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ContentCategoryType) -> str:
    return value
