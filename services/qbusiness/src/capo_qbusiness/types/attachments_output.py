"""Generated from Smithy shape ``com.amazonaws.qbusiness#AttachmentsOutput``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.attachment_output

AttachmentsOutput: TypeAlias = list[
    "capo_qbusiness.types.attachment_output.AttachmentOutput"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AttachmentsOutput:
    import capo_qbusiness.types.attachment_output

    out: AttachmentsOutput = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qbusiness.types.attachment_output._deserialize_json(item))
    return out
