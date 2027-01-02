"""Generated from Smithy shape ``com.amazonaws.sesv2#AttachmentContentDisposition``."""

from typing import Literal, TypeAlias

AttachmentContentDisposition: TypeAlias = Literal[
    "ATTACHMENT",
    "INLINE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AttachmentContentDisposition) -> str:
    return value
