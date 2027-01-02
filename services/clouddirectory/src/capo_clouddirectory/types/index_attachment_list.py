"""Generated from Smithy shape ``com.amazonaws.clouddirectory#IndexAttachmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_clouddirectory.types.index_attachment

IndexAttachmentList: TypeAlias = list[
    "capo_clouddirectory.types.index_attachment.IndexAttachment"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IndexAttachmentList:
    import capo_clouddirectory.types.index_attachment

    out: IndexAttachmentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_clouddirectory.types.index_attachment._deserialize_json(item))
    return out
