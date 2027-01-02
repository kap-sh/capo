"""Generated from Smithy shape ``com.amazonaws.qbusiness#ContentType``."""

from typing import Literal, TypeAlias

ContentType: TypeAlias = Literal[
    "PDF",
    "HTML",
    "MS_WORD",
    "PLAIN_TEXT",
    "PPT",
    "RTF",
    "XML",
    "XSLT",
    "MS_EXCEL",
    "CSV",
    "JSON",
    "MD",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ContentType) -> str:
    return value
