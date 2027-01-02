"""Generated from Smithy shape ``com.amazonaws.sesv2#AttachmentContentTransferEncoding``."""

from typing import Literal, TypeAlias

AttachmentContentTransferEncoding: TypeAlias = Literal[
    "BASE64",
    "QUOTED_PRINTABLE",
    "SEVEN_BIT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AttachmentContentTransferEncoding) -> str:
    return value
