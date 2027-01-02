"""Generated from Smithy shape ``com.amazonaws.workdocs#FolderContentType``."""

from typing import Literal, TypeAlias

FolderContentType: TypeAlias = Literal[
    "ALL",
    "DOCUMENT",
    "FOLDER",
]


# --- restJson1 ser/de ---
def _serialize_json(value: FolderContentType) -> str:
    return value
