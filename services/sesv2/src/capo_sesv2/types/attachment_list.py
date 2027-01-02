"""Generated from Smithy shape ``com.amazonaws.sesv2#AttachmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.attachment

AttachmentList: TypeAlias = list["capo_sesv2.types.attachment.Attachment"]


# --- restJson1 ser/de ---
def _serialize_json(value: AttachmentList) -> list:
    import capo_sesv2.types.attachment

    out: list = []
    for item in value:
        out.append(capo_sesv2.types.attachment._serialize_json(item))
    return out
