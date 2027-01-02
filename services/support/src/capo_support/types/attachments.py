"""Generated from Smithy shape ``com.amazonaws.support#Attachments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_support.types.attachment

Attachments: TypeAlias = list["capo_support.types.attachment.Attachment"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Attachments) -> list:
    import capo_support.types.attachment

    out: list = []
    for item in value:
        out.append(capo_support.types.attachment._serialize_aws_json_1_1(item))
    return out
