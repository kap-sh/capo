"""Generated from Smithy shape ``com.amazonaws.support#AttachmentSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_support.types.attachment_details

AttachmentSet: TypeAlias = list[
    "capo_support.types.attachment_details.AttachmentDetails"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AttachmentSet:
    import capo_support.types.attachment_details

    out: AttachmentSet = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_support.types.attachment_details._deserialize_aws_json_1_1(item)
        )
    return out
