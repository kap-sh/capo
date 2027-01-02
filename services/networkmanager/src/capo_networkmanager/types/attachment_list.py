"""Generated from Smithy shape ``com.amazonaws.networkmanager#AttachmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.attachment

AttachmentList: TypeAlias = list["capo_networkmanager.types.attachment.Attachment"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AttachmentList:
    import capo_networkmanager.types.attachment

    out: AttachmentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_networkmanager.types.attachment._deserialize_json(item))
    return out
