"""Generated from Smithy shape ``com.amazonaws.ssm#AttachmentInformationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.attachment_information

AttachmentInformationList: TypeAlias = list[
    "capo_ssm.types.attachment_information.AttachmentInformation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AttachmentInformationList:
    import capo_ssm.types.attachment_information

    out: AttachmentInformationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm.types.attachment_information._deserialize_aws_json_1_1(item)
        )
    return out
