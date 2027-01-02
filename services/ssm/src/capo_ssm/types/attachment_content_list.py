"""Generated from Smithy shape ``com.amazonaws.ssm#AttachmentContentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.attachment_content

AttachmentContentList: TypeAlias = list[
    "capo_ssm.types.attachment_content.AttachmentContent"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AttachmentContentList:
    import capo_ssm.types.attachment_content

    out: AttachmentContentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm.types.attachment_content._deserialize_aws_json_1_1(item))
    return out
