"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#Attachments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_global_accelerator.types.attachment

Attachments: TypeAlias = list["capo_global_accelerator.types.attachment.Attachment"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Attachments:
    import capo_global_accelerator.types.attachment

    out: Attachments = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_global_accelerator.types.attachment._deserialize_aws_json_1_1(item)
        )
    return out
