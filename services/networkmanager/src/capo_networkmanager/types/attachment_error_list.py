"""Generated from Smithy shape ``com.amazonaws.networkmanager#AttachmentErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.attachment_error

AttachmentErrorList: TypeAlias = list[
    "capo_networkmanager.types.attachment_error.AttachmentError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AttachmentErrorList:
    import capo_networkmanager.types.attachment_error

    out: AttachmentErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_networkmanager.types.attachment_error._deserialize_json(item))
    return out
